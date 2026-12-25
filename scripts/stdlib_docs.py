"""Extract explicit EL documentation comments into portable data and Markdown.

No compiler, imports, macros or examples are executed. Run --help for usage.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import posixpath
import re
import sys
import tempfile
from urllib.parse import quote


SOURCE_URL = "https://github.com/steve02081504/el/blob/master/src/stdlib"
DECLARATIONS = {"fn", "class", "interface", "let", "const", "get", "set", "constructor", "destructor", "operator", "syntax", "enum", "data", "macro"}


class DocumentationError(ValueError):
	pass


COMMENT_START = re.compile(r"(?<![^ \t\r\n])(?://[/!]?|/\*\*?)(?=[ \t\r\n]|\Z)")
LINE_END = re.compile(r"[^\r\n]*")


def tokens(source, position=0):
	"""Yield (kind, text, start, end); keep literals opaque and comments distinct."""
	pattern = re.compile(r'\s+|(?P<raw>#+)"|[\w]+|.', re.UNICODE)
	if position == 0 and source.startswith("#!"):
		position = LINE_END.match(source).end()
		yield "comment", source[:position], 0, position
	previous = ""
	while position < len(source):
		match = pattern.match(source, position)
		text = match.group()
		end = match.end()
		kind = "code"
		marker = COMMENT_START.match(source, position) if text == "/" else None
		if text.isspace():
			kind = "space"
		elif marker and marker.group().startswith("//"):
			end = LINE_END.match(source, marker.end()).end()
			line_start = max(source.rfind("\n", 0, position), source.rfind("\r", 0, position)) + 1
			kind = "doc" if marker.group() in ("///", "//!") and not source[line_start:position].strip() else "comment"
		elif marker:
			close = source.find("*/", marker.end())
			if close < 0:
				raise DocumentationError("unterminated block comment")
			end = close + 2
			kind = "comment"
		elif match.group("raw"):
			closing = '"' + match.group("raw")
			last = source.find(closing, end)
			if last < 0:
				raise DocumentationError("unterminated raw string")
			end = last + len(closing)
			kind = "literal"
		elif text in ('"', "'", "`"):
			end = quoted_end(source, position)
			kind = "literal"
		elif text == "/" and previous in ("import", "export"):
			in_class = False
			while end < len(source):
				char = source[end]
				end += 1
				if char == "\\":
					end += 1
				elif char == "[":
					in_class = True
				elif char == "]":
					in_class = False
				elif char == "/" and not in_class:
					break
			else:
				raise DocumentationError("unterminated import regex")
			kind = "literal"
		if kind not in ("space", "comment", "doc"):
			previous = text
		yield kind, source[position:end], position, end
		position = end


EXTERNAL_DIRECTIVE = re.compile(r"//[ \t]+@external\b(.*)")


def external_declarations(specification):
	"""Parse the comma-separated names and their EL type expressions."""
	parts = []
	start = 0
	stack = []
	closers = {"(": ")", "[": "]", "{": "}", "<": ">"}
	for kind, value, offset, end in tokens(specification):
		if kind != "code":
			continue
		if value == "," and not stack:
			parts.append((start, specification[start:offset]))
			start = end
		elif value in closers:
			stack.append(closers[value])
		elif stack and value == stack[-1]:
			stack.pop()
	if stack:
		raise DocumentationError("unbalanced type in // @external")
	parts.append((start, specification[start:]))
	result = []
	for start, part in parts:
		name, colon, expression = part.partition(":")
		type_offset = start + len(name) + len(colon) + len(expression) - len(expression.lstrip())
		name, expression = name.strip(), expression.strip()
		if not colon or not name.isidentifier() or not expression:
			raise DocumentationError("each external needs a type, for example // @external sample: Number")
		result.append((name, expression, type_offset))
	return result


def quoted_end(source, start):
	quote = source[start]
	position = start + 1
	while position < len(source):
		char = source[position]
		if char == "\\":
			position += 2
			continue
		if char == quote:
			return position + 1
		if quote == "`" and source.startswith("${", position):
			# Tokenize interpolation so nested strings/templates cannot close the outer one.
			depth = 1
			for kind, text, _, end in tokens(source, position + 2):
				if kind == "code" and text in ("{", "}"):
					depth += 1 if text == "{" else -1
					if depth == 0:
						position = end
						break
			else:
				raise DocumentationError("unterminated template interpolation")
			continue
		position += 1
	raise DocumentationError("unterminated string")


def signature(source, stream, start, api_name=None):
	position = start
	while position < len(stream) and stream[position][0] == "space":
		position += 1
	if position == len(stream):
		raise DocumentationError(":api must precede a declaration")
	first = stream[position][2]
	if api_name and stream[position][1] == "export" and (match := NAMED_SOURCE.match(source, first)):
		if api_name not in {local for _, _, local in named_source(source, first)}:
			raise DocumentationError(":api name does not match the following re-export")
		return match[0], source.count("\n", 0, first) + 1
	if stream[position][1] not in DECLARATIONS | {"@", "export", "static", "virtual", "override", "implicit"}:
		raise DocumentationError(":api must immediately precede a supported declaration")
	depth = []
	seen_declaration = False
	for index in range(position, len(stream)):
		kind, text, begin, end = stream[index]
		if kind in ("doc", "comment"):
			raise DocumentationError("place :api directly before its declaration, including attributes")
		if kind == "code":
			if text in ("import", "from", "{") and not depth and not seen_declaration:
				raise DocumentationError(":api cannot bind across an import or re-export")
			if text in DECLARATIONS and not depth:
				seen_declaration = True
			if text in ("{", "=", ";") and not depth and seen_declaration:
				return source[first:begin].strip(), source.count("\n", 0, first) + 1
			if text == "<" and (depth[-1:] == ["<"] or (
				not depth and seen_declaration and re.search(r"\b(?:fn|class|interface|data)\s+\w+\s*$", source[first:begin])
			)):
				depth.append(text)
			elif text == ">" and depth[-1:] == ["<"]:
				depth.pop()
			elif text in ("(", "["):
				depth.append(text)
			elif text in (")", "]"):
				if not depth or depth.pop() != {")": "(", "]": "["}[text]:
					raise DocumentationError("unbalanced declaration")
		if kind == "space" and "\n" in text and seen_declaration and not depth:
			return source[first:begin].strip(), source.count("\n", 0, first) + 1
	raise DocumentationError("unsupported or incomplete declaration after :api")


def initializer_expression(sig, source, line, name):
	"""Read a balanced top-level variable initializer without evaluating it."""
	if "." in name or not re.search(r"\b(?:let|const)\s+\w+(?:\s*:[^=]+)?$", sig):
		return None
	start_line = sum(len(part) for part in source.splitlines(keepends=True)[:line - 1])
	start = source.find(sig, start_line)
	if start < 0:
		return None
	position = start + len(sig)
	while position < len(source) and source[position] in " \t": position += 1
	if position >= len(source) or source[position] != "=" or source[position:position + 2] in ("==", "=>"):
		return None
	position += 1
	while position < len(source) and source[position] in " \t": position += 1
	begin = position
	stack = []
	last = None
	pairs = {")": "(", "]": "[", "}": "{"}
	for kind, text, offset, end in tokens(source, begin):
		if kind == "space" and "\n" in text and not stack:
			break
		if kind in ("comment", "doc") and not stack:
			break
		if kind == "code":
			if text in ("(", "[", "{"): stack.append(text)
			elif text in pairs:
				if not stack or stack.pop() != pairs[text]: return None
			elif text in (";", ",") and not stack:
				if text == ",": return None
				break
		if kind not in ("space", "comment", "doc"):
			last = (text, end)
	if stack or not last or last[0] in ("+", "-", "*", "/", ".", "=", "&", "|", "^", ":", "?", "<", ">", "!"):
		return None
	result = source[begin:last[1]].strip()
	# A following operator can continue an expression across a newline.
	rest = source[last[1]:].lstrip()
	if not COMMENT_START.match(source, len(source) - len(rest)) and rest.startswith((".", "+", "-", "*", "/", "&", "|", "^")):
		return None
	return result or None


def declaration_metadata(sig, source, declaration_line, name):
	"""Extract only simple lexical types; this is not semantic type inference."""
	owner = name.split("~")[0].rpartition(".")[0] or None
	value_type = None
	return_type = None
	binding = re.search(r"\b(?:let|const)\s+\w+\s*:\s*([^=\n]+)$", sig)
	if binding:
		value_type = binding.group(1).strip()
	elif re.search(r"\b(?:let|const)\s+\w+\s*$", sig):
		line = source.splitlines()[declaration_line - 1]
		match = re.search(r"\b(?:let|const)\s+\w+\s*=\s*([A-Za-z_]\w*)\s*\([^()]*\)\s*;?\s*$", line)
		if match:
			value_type = match.group(1)
	# Inspect only the declaration's outer parameter list, not callback parameters.
	decl = re.search(r"\b(fn|operator|get)\s*(?:[A-Za-z_]\w*)?", sig)
	if decl:
		tail = sig[decl.end():]
		if decl.group(1) == "get":
			match = re.fullmatch(r"\s*(?:\(\s*\))?\s*:\s*(.+)", tail, re.S)
		else:
			match = re.fullmatch(r"\s*<.*>\s*:\s*(type)\s*", tail, re.S)
			start = tail.find("(")
			if not match and start >= 0:
				depth = 0
				for kind, text, _, end in tokens(tail, start):
					if kind != "code": continue
					if text == "(": depth += 1
					elif text == ")":
						depth -= 1
						if depth == 0:
							match = re.fullmatch(r"\s*:\s*(.+)", tail[end:], re.S)
							break
		if match:
			return_type = match.group(1).strip()
	return {"value_type": value_type, "owner": owner, "return_type": return_type}


NAMED_SOURCE = re.compile(r'(?:export\s+(?P<single>\w+(?:\s+as\s+\w+)?)|(?:export|import)\s*\{(?P<group>[^{}]*)\})\s*from\s*"(?P<uri>(?:file|el):[^"\n]*)"')


def named_source(text, start):
	match = NAMED_SOURCE.match(text, start)
	if match:
		for item in (match["single"] or match["group"]).split(","):
			part = re.fullmatch(r'\s*(\w+)(?:\s+as\s+(\w+))?\s*', item)
			if part:
				yield match["uri"], part[1], part[2] or part[1]


def external_export_names(code, start):
	"""Read the local names of an explicit export extern declaration."""
	group = code[start][1] == "{"
	position = start + group
	stack = []
	names = []
	name = None
	alias = False
	closers = {"(": ")", "[": "]", "{": "}", "<": ">"}
	for index, (kind, token, _, _) in enumerate(code[position:], position):
		if not stack and kind == "code":
			if token in (",", "}", "from"):
				if name:
					names.append(name)
				name = None
				alias = False
				if token != "," or not group:
					break
			elif token == "@" or code[index - 1][1] == "@":
				continue
			elif token == "as":
				alias = True
			elif token.isidentifier() and (name is None or alias):
				name = token
				alias = False
		if kind != "code":
			if name is None and not stack:
				name = ""  # A quoted foreign name requires a local alias.
			continue
		if token in closers:
			stack.append(closers[token])
		elif stack and token == stack[-1]:
			stack.pop()
	return names


def source_path(sources, path, uri):
	"""Resolve only modules present in the same source snapshot as the declarations."""
	target = uri[3:].lstrip("/") if uri.startswith("el:") else posixpath.join(posixpath.dirname(path), uri[5:])
	target = posixpath.normpath(target)
	if target in sources:
		return target
	index = posixpath.normpath(posixpath.join(target, "index.el"))
	return index if index in sources else None


def prelude_environment(sources, entries):
	"""Follow named and regex re-exports without evaluating modules."""
	by_identity = {}
	for entry in entries:
		name = entry["name"].split("~")[0]
		if entry["kind"] == "api" and "." not in name:
			by_identity.setdefault((entry["source"], name), entry)
	cache = {}
	patterns = {}

	def module(path):
		if path not in sources:
			return {}, {}
		if path in cache:
			return cache[path]
		text = sources[path]
		stream = list(tokens(text))
		preprocessed = requires_preprocessing(text, stream)
		# Explicit names are visible to the collision check even when a branch is target-dependent.
		code = [(k, t, start, end) for k, t, start, end in stream if k not in ("space", "comment", "doc")]
		stream_positions = {token[2]: i for i, token in enumerate(stream)}
		exports, declarations = {}, {}
		for i, (kind, token, start, end) in enumerate(code):
			if kind != "code":
				continue
			if token == "export":
				if i + 2 < len(code) and code[i + 1][1] == "extern":
					for name in external_export_names(code, i + 2):
						declarations.setdefault(name, [])
					continue
				if names := list(named_source(text, start)):
					for uri, original, local in names:
						exports.setdefault(local, []).append((source_path(sources, path, uri), original))
				elif selector := re.match(r'export\s+/((?:\\.|[^/\n])*)/\s+from\s+"((?:file|el):[^"\n]*)"', text[start:]):
					target = source_path(sources, path, selector[2])
					try:
						patterns.setdefault(path, []).append((target, re.compile(selector[1])))
					except re.error:
						pass
				else:
					# Skip attributes, then capture a straightforward exported declaration.
					match = re.match(r'export\s+(?:(?:lazy|extern)\s+)?(?:@\w+(?::\w+)*(?:\([^\n]*?\))?\s+)*(fn|class|interface|let|const|syntax|enum|data|macro)\s+(?:adjacent\s+(?:\([^)\n]*\)\s*)?)?(\w+)', text[start:])
					if match:
						name = match[2]
						items = declarations.setdefault(name, [])
						if preprocessed:
							continue
						try:
							sig, line = signature(text, stream, stream_positions[start])
						except DocumentationError:
							continue
						metadata = declaration_metadata(sig, text, line, name)
						items.append((line, sig, metadata["value_type"], match[1] == "fn"))
		cache[path] = exports, declarations
		return exports, declarations
	paths = sources.keys()
	for path in paths:
		module(path)
	changed = True
	while changed:
		changed = False
		for path, selectors in patterns.items():
			outgoing, _ = module(path)
			for target, selector in selectors:
				exports, declarations = module(target)
				for name in sorted(set(exports) | set(declarations)):
					if selector.search(name) and (target, name) not in outgoing.get(name, []):
						outgoing.setdefault(name, []).append((target, name))
						changed = True

	def resolve(path, name, seen, origins=None):
		if (path, name) in seen:
			return None
		exports, declarations = module(path)
		candidates = []
		local = declarations.get(name, [])
		if origins is not None and (name in declarations or not exports.get(name)):
			origins[path, name] = local
		if local:
			# Same-module declarations form an overload/type family, not ambiguous imports.
			entry = by_identity.get((path, name))
			line = entry["declaration_line"] if entry else local[0][0]
			sig = entry["signature"] if entry else "\n".join(item[1] for item in local)
			value_types = {item[2] for item in local}
			value_type = next(iter(value_types)) if len(value_types) == 1 else None
			candidates.append((entry["id"] if entry else None, path, line, sig, value_type, entry is not None))
		for target, original in exports.get(name, []):
			resolved = resolve(target, original, seen | {(path, name)}, origins)
			if resolved is not None:
				# Use the documented public declaration and the resolved value type.
				if entry := by_identity.get((path, name)):
					resolved = (entry["id"], path, entry["declaration_line"], entry["signature"], resolved[4], True)
				candidates.append(resolved)
		unique = list(dict.fromkeys(candidates))
		if len(unique) == 1:
			return unique[0]
		documented = [candidate for candidate in unique if candidate[-1]]
		if len(documented) == 1:
			return documented[0]
		if documented:
			return None, None, None, None, None, True
		return None

	def binding(path, name, *, environment=False):
		origins = {} if environment else None
		resolved = resolve(path, name, set(), origins)
		if origins and len(origins) > 1 and all(group and all(item[3] for item in group) for group in origins.values()):
			function_sources = []
			for (source, original), group in sorted(origins.items()):
				entry = by_identity.get((source, original))
				function_sources.append({"id": entry["id"] if entry else None, "source": source, "line": group[0][0],
					"signatures": [item[1] for item in group]})
			return {"id": None, "source": None, "line": None, "signature": None, "value_type": None,
				"function_sources": function_sources, "documented": any(item["id"] for item in function_sources)}
		if not resolved:
			return {"id": None, "source": None, "line": None, "signature": None, "value_type": None}
		identity, source, line, signature_text, value_type, documented = resolved
		item = {"id": identity, "source": source, "line": line, "signature": signature_text, "value_type": value_type}
		if documented and identity is None:
			item["documented"] = True
		return item
	exports, declarations = module("index.el")
	result = [{"name": name, **binding("index.el", name, environment=True)}
		for name in sorted(set(exports) | set(declarations), key=lambda name: (name.casefold(), name))]
	public_exports = {}
	for path in paths:
		reexports, declarations = module(path)
		names = set(reexports) | set(declarations)
		if path == "index.el":
			bindings = {item["name"]: {key: value for key, value in item.items() if key not in ("name", "function_sources")} for item in sorted(result, key=lambda item: item["name"])}
		else:
			bindings = {name: binding(path, name) for name in sorted(names)}
		for item in bindings.values():
			del item["signature"]
		public_exports[path.removesuffix(".el")] = bindings
	return result, public_exports


def type_index(sources, entries):
	"""Index lexical type declarations and resolve names in their defining module."""
	documented = {}
	for e in entries:
		if e["kind"] != "api": continue
		name = e["name"].split("~")[0]
		kind_match = re.search(r"\b(class|interface|enum|data|fn|let|const)\s+" + re.escape(name) + r"\b", e["signature"])
		if kind_match: documented.setdefault((e["source"], name, kind_match[1]), []).append(e["id"])
	modules, definitions = {}, []
	for path, text in sources.items():
		stream = list(tokens(text))
		if requires_preprocessing(text, stream):
			continue
		local, imports, reexports, exported = {}, {}, {}, set()
		depth = 0
		for i, (kind, token, start, end) in enumerate(stream):
			if kind != "code": continue
			if depth == 0 and token in ("import", "export"):
				for uri, original, name in named_source(text, start):
					target = source_path(sources, path, uri)
					if target is None: continue
					imports.setdefault(name, []).append((target, original))
					if token == "export":
						reexports.setdefault(name, []).append((target, original))
			if depth == 0 and token in ("class", "interface", "enum", "data", "fn", "let", "const"):
				try: sig, line = signature(text, stream, i)
				except DocumentationError: continue
				match = re.match(r'(?:class|interface|enum|data|fn|let|const)\s+(\w+)', sig)
				if not match: continue
				name = match[1]
				metadata = declaration_metadata(sig, text, line, name)
				if token in ("fn", "let", "const") and (metadata["return_type"] if token == "fn" else metadata["value_type"]) != "type": continue
				initializer = initializer_expression(sig, text, line, name)
				ids = documented.get((path, name, token), [])
				definition = {"name": name, "source": path, "line": line, "signature": sig, "id": ids[0] if len(ids) == 1 else None, "initializer": initializer}
				local.setdefault(name, []).append(definition)
				definitions.append(definition)
				# Export may precede attributes on the same line.
				prefix = text[text.rfind("\n", 0, start) + 1:start]
				if re.search(r'\bexport\b', prefix): exported.add(name)
				else:
					previous = text[:text.rfind("\n", 0, start)].splitlines()
					while previous and previous[-1].strip().startswith("@"):
						previous.pop()
					if previous and re.match(r'\s*export\s+@', previous[-1]): exported.add(name)
			if token == "{": depth += 1
			elif token == "}": depth = max(0, depth - 1)
		modules[path] = (local, imports, reexports, exported, bool(re.search(r'@module\s*\(\s*prelude\s*:\s*f', text)))
	def exported_resolve(path, name, seen):
		if (path, name) in seen or path not in modules: return None
		local, _, reexports, exported, _ = modules[path]
		found = []
		if name in exported: found.extend(local.get(name, []))
		for target, original in reexports.get(name, []):
			item = exported_resolve(target, original, seen | {(path, name)})
			if item is None: return None
			found.append(item)
		# Type binding is preferable to same-named type factory, e.g. Bool.
		bindings = [x for x in found if re.match(r'(?:let|const)\b', x["signature"])]
		nominal = [x for x in found if re.match(r'(?:class|interface|enum|data)\b', x["signature"])]
		if bindings: found = bindings
		elif nominal: found = nominal
		unique = {(x["source"], x["line"]): x for x in found}
		return next(iter(unique.values())) if len(unique) == 1 else None
	conditional_cache = {}
	def conditional_export(path, name):
		key = (path, name)
		if key in conditional_cache: return conditional_cache[key]
		conditional_cache[key] = None
		if path not in modules: return None
		text = sources[path]
		stream = [item for item in tokens(text) if item[0] not in ("space", "comment", "doc")]
		depth = 0
		for i, (kind, token, start, end) in enumerate(stream):
			if kind != "code": continue
			if depth == 0 and token == "if":
				# Locate the top-level bodies using balanced token pairs, then require else.
				j = i + 1; parens = 0
				while j < len(stream):
					t = stream[j][1]
					if stream[j][0] == "code":
						if t == "(": parens += 1
						elif t == ")": parens -= 1
						elif t == "{" and parens == 0: break
					j += 1
				if j == len(stream): continue
				def close(opening):
					level = 0
					for index in range(opening, len(stream)):
						if stream[index][0] != "code": continue
						if stream[index][1] == "{": level += 1
						elif stream[index][1] == "}":
							level -= 1
							if level == 0: return index
					return None
				first_end = close(j)
				if first_end is None or first_end + 2 >= len(stream) or stream[first_end + 1][1] != "else" or stream[first_end + 2][1] != "{": continue
				second = first_end + 2; last = close(second)
				if last is None: continue
				def branch_exports(first, last_index):
					found = []
					level = 0
					for n in range(first + 1, last_index):
						k, t, a, _ = stream[n]
						if k != "code": continue
						if level == 0 and t == "export":
							found.extend(uri for uri, _, local in named_source(text, a) if local == name)
						if t == "{": level += 1
						elif t == "}": level -= 1
					return found
				if len(branch_exports(j, first_end)) == 1 and len(branch_exports(second, last)) == 1:
					identity = path.removesuffix(".el") + "::conditional:" + name
					item = {"name": name, "source": path, "line": text.count("\n", 0, start) + 1, "signature": text[start:stream[last][3]], "id": None, "initializer": None, "anchor": anchor(identity), "conditional": True}
					conditional_cache[key] = item
					definitions.append(item)
					return item
			if token == "{": depth += 1
			elif token == "}": depth = max(0, depth - 1)
		return None
	def resolve(path, name):
		if path not in modules: return None
		local, imports, _, _, disabled = modules[path]
		found = local.get(name, [])
		bindings = [x for x in found if re.match(r'(?:let|const)\b', x["signature"])]
		nominal = [x for x in found if re.match(r'(?:class|interface|enum|data)\b', x["signature"])]
		if bindings: found = bindings
		elif nominal: found = nominal
		if found: return found[0] if len(found) == 1 else None
		if name in imports:
			resolved = [exported_resolve(target, original, set()) or conditional_export(target, original) for target, original in imports[name]]
			if any(x is None for x in resolved): return None
			unique = {(x["source"], x["line"]): x for x in resolved}
			return next(iter(unique.values())) if len(unique) == 1 else None
		return None if disabled else exported_resolve("index.el", name, set())
	builtins = {"type": "reference/language/types.md", "any": "reference/language/types.md", "ptr": "reference/language/foreign.md"}
	for entry in entries:
		if entry["kind"] != "api": continue
		refs = {}
		for field in ("value_type", "return_type"):
			expression = entry.get(field)
			if not expression: continue
			items = []
			for match in re.finditer(r'[A-Za-z_]\w*', expression):
				name = match.group()
				if expression[match.end():].lstrip().startswith(":"): continue
				target = resolve(entry["source"], name)
				if target:
					identity = target["source"].removesuffix(".el") + "::" + target["name"]
					location = {"type": "conditional" if target.get("conditional") else "definition", "source": target["source"], "name": target["name"], "id": target["id"], "path": page_path(target["source"]) if target["id"] else "types.md", "fragment": target.get("anchor") or anchor(target["id"] or identity)}
				elif name in builtins:
					location = {"type": "builtin", "source": None, "name": name, "id": None, "path": builtins[name], "fragment": None}
				else:
					location = None
				items.append({"name": name, "start": match.start(), "end": match.end(), "target": location})
			refs[field] = items
		entry["type_references"] = refs
	return definitions


def lexical_type_scopes(sources, entries, definitions):
	"""Resolve visible factory parameters and local type bindings from lexical blocks."""
	by_source = {}
	for entry in entries:
		if entry["kind"] == "api" and any(ref["target"] is None for refs in entry.get("type_references", {}).values() for ref in refs):
			by_source.setdefault(entry["source"], []).append(entry)
	parameters = []
	for source, source_entries in by_source.items():
		text = sources[source]
		stream = list(tokens(text))
		# Pair brace tokens once; literals and comments cannot introduce scopes.
		stack, pairs = [], {}
		for i, (kind, token, start, end) in enumerate(stream):
			if kind != "code": continue
			if token == "{": stack.append(i)
			elif token == "}" and stack:
				opening = stack.pop(); pairs[opening] = i
		scopes = []
		for i, (kind, token, start, end) in enumerate(stream):
			if kind != "code" or token != "fn": continue
			try: sig, line = signature(text, stream, i)
			except DocumentationError: continue
			name_match = re.match(r'fn\s+(\w+)\s*\(', sig)
			if not name_match: continue
			# The function body immediately follows its signature; expression functions have no block.
			body = next((j for j in range(i + 1, len(stream)) if stream[j][2] >= start + len(sig) and stream[j][0] not in ("space", "comment", "doc")), None)
			if body is None or stream[body][1] != "{" or body not in pairs: continue
			params = []
			param_text = sig[name_match.end():]
			level = 0; pieces = []; part_start = 0
			for match in re.finditer(r'[()\[\]{}]|,', param_text):
				ch = match.group()
				if ch in '([{': level += 1
				elif ch in ')]}':
					if level == 0:
						pieces.append(param_text[part_start:match.start()]); break
					level -= 1
				elif ch == ',' and level == 0:
					pieces.append(param_text[part_start:match.start()]); part_start = match.end()
			for piece in pieces:
				match = re.match(r'\s*(\w+)\s*(?::\s*([^=]+))?', piece)
				if match: params.append((match[1], "type" if (match[2] or "").strip() == "type" else "value"))
			scopes.append({"start": stream[body][2], "end": stream[pairs[body]][3], "line": line, "signature": sig, "name": name_match[1], "params": params, "body": body, "close": pairs[body]})
		for entry in source_entries:
			offset = sum(len(line) for line in text.splitlines(keepends=True)[:entry["declaration_line"] - 1])
			containing = [scope for scope in scopes if scope["start"] < offset < scope["end"]]
			containing.sort(key=lambda scope: scope["start"], reverse=True)
			# Include the API's own parameter list for dimensions in its return type.
			own = next((scope for scope in scopes if scope["line"] == entry["declaration_line"] or (scope["line"] >= entry["declaration_line"] and scope["line"] <= entry["declaration_line"] + entry["signature"].count("\n"))), None)
			if own: containing.insert(0, own)
			for field, refs in entry["type_references"].items():
				for ref in refs:
					if ref["target"]: continue
					name = ref["name"]
					for scope in containing:
						param = next((kind for param_name, kind in scope["params"] if param_name == name), None)
						if param:
							identity = source.removesuffix(".el") + f"::parameter@{scope['line']}:{name}"
							item = {"name": name, "source": source, "line": scope["line"], "signature": scope["signature"], "kind": param, "anchor": anchor(identity)}
							if item not in parameters: parameters.append(item)
							ref["target"] = {"type": "parameter", "source": source, "name": name, "id": None, "path": "types.md", "fragment": item["anchor"], "parameter_kind": param}
							break
						# A direct local binding in the enclosing function is visible in its nested class.
						depth = 0
						for j in range(scope["body"] + 1, scope["close"]):
							k, token, start, end = stream[j]
							if start >= offset: break
							if k != "code": continue
							if token == "{": depth += 1
							elif token == "}": depth -= 1
							if depth != 0 or token not in ("let", "const"): continue
							match = re.match(r'(?:let|const)\s+' + re.escape(name) + r'\b', text[start:])
							if not match: continue
							line_end = text.find("\n", start)
							if line_end < 0: line_end = len(text)
							declaration = text[start:line_end]
							type_parameters = {param_name for param_name, kind in scope["params"] if kind == "type"}
							alias = re.match(r'(?:let|const)\s+\w+\s*=\s*(\w+)\s*$', declaration.strip())
							if not (re.match(r'(?:let|const)\s+\w+\s*:\s*type\b', declaration) or re.search(r'=\s*(?:@[^\n]*\s+)?class\b', declaration) or (alias and alias[1] in type_parameters)):
								continue
							line = text.count("\n", 0, start) + 1
							identity = source.removesuffix(".el") + f"::local@{line}:{name}"
							fragment = anchor(identity)
							definition = {"name": name, "source": source, "line": line, "signature": text[start:text.find("\n", start)].strip(), "id": None, "initializer": None, "anchor": fragment}
							if definition not in definitions: definitions.append(definition)
							ref["target"] = {"type": "definition", "source": source, "name": name, "id": None, "path": "types.md", "fragment": fragment}
							break
						if ref["target"]: break
	return parameters


def example_externals(code):
	declared = []
	for kind, text, _, _ in tokens(code):
		if kind == "space":
			continue
		if kind not in ("comment", "doc"):
			break
		marker = EXTERNAL_DIRECTIVE.match(text)
		if marker:
			declared.extend({"name": name, "type": expression} for name, expression, _ in external_declarations(marker[1]))
	return declared


def _common_indent(lines):
	common = None
	for line in lines:
		if not line.strip():
			continue
		indent = line[:len(line) - len(line.lstrip(" \t"))]
		if common is None:
			common = indent
		else:
			limit = 0
			while limit < len(common) and limit < len(indent) and common[limit] == indent[limit]:
				limit += 1
			common = common[:limit]
	return common or ""


def _parse_example_blocks(raw_lines, body_line):
	blocks = []
	i = 0
	n = len(raw_lines)
	while i < n:
		line = raw_lines[i]
		header = re.fullmatch(r"([ \t]*):([a-z][a-z0-9_-]*)[ \t]*", line)
		if not header:
			i += 1
			continue
		base_indent, kind = header[1], header[2]
		i += 1
		block_lines = []
		first_code_line = None
		while i < n:
			cur = raw_lines[i]
			if not cur.strip():
				block_lines.append("")
				i += 1
				continue
			cur_indent = cur[:len(cur) - len(cur.lstrip(" \t"))]
			if len(cur_indent) > len(base_indent) and cur_indent.startswith(base_indent):
				if first_code_line is None:
					first_code_line = body_line + i
				block_lines.append(cur)
				i += 1
				continue
			break
		while block_lines and not block_lines[-1].strip():
			block_lines.pop()
		while block_lines and not block_lines[0].strip():
			block_lines.pop(0)
		inner = _common_indent(block_lines)
		code_lines = [cl[len(inner):] if cl.startswith(inner) else cl for cl in block_lines]
		code = ("\n".join(code_lines) + "\n") if code_lines else ""
		blocks.append((kind, code, first_code_line or (body_line + i)))
	return blocks


def parse_comment(lines, first_line):
	first = re.fullmatch(r":(module|api)\s+(.+)", lines[0])
	if not first:
		raise DocumentationError("documentation starts with :module title or :api name")
	kind, name = first.groups()
	if kind == "api" and not re.fullmatch(r"[^\s/\\:#]+(?:~[\w-]+)?", name):
		raise DocumentationError("invalid API name; use a qualified name and optional ~overload label")
	sections = [{"tag": "description", "value": "", "lines": [], "body_line": first_line + 1}]
	verb_indent = None
	for offset, line in enumerate(lines[1:], 1):
		if verb_indent is not None:
			if not line.strip():
				sections[-1]["lines"].append(line)
				continue
			cur_indent = line[:len(line) - len(line.lstrip(" \t"))]
			if len(cur_indent) > len(verb_indent) and cur_indent.startswith(verb_indent):
				sections[-1]["lines"].append(line)
				continue
			verb_indent = None
		verb_header = re.fullmatch(r"([ \t]*):(el|els|esh|eol|text|math|flow)[ \t]*", line)
		if verb_header:
			verb_indent = verb_header[1]
			sections[-1]["lines"].append(line)
			continue
		if line.startswith(":"):
			tag, _, value = line[1:].partition(" ")
			if tag not in ("param", "returns", "throws", "note", "example", "see"):
				raise DocumentationError(f"unknown documentation tag :{tag}")
			if not value.strip():
				raise DocumentationError(f":{tag} requires text")
			sections.append({"tag": tag, "value": value.strip(), "lines": [], "body_line": first_line + offset + 1})
		else:
			sections[-1]["lines"].append(line)
	for section in sections:
		raw_lines = section.pop("lines")
		body = "\n".join(raw_lines)
		body_line = section.pop("body_line")
		section["markdown"] = body.strip()
		if section["tag"] == "example":
			blocks = _parse_example_blocks(raw_lines, body_line)
			if blocks is None or [block[0] for block in blocks] not in (["el"], ["el", "text"]):
				raise DocumentationError(":example requires one :el block and an optional :text expected-output block")
			section["markdown"] = "\n\n".join(f"```{language}\n{content}```" for language, content, _ in blocks)
			code = blocks[0][1]
			source_line = blocks[0][2]
			section.update(code=code, expected_stdout=blocks[1][1] if len(blocks) == 2 else None,
				source_line=source_line, external=example_externals(code), verification="not-run")
	if kind == "api" and not sections[0]["markdown"]:
		raise DocumentationError("a description is required")
	if kind == "api" and not any(section["tag"] == "example" for section in sections):
		raise DocumentationError("each API requires a concrete :example")
	return {"kind": kind, "name": name, "sections": sections}


def labeled_attribute_fields(stream):
	"""Split named fields at the group's own comma and colon delimiters."""
	parts, field_start, depth = [], 0, []
	pairs = {"(": ")", "[": "]", "{": "}"}
	for index, (_, value, _, _) in enumerate(stream):
		if value in pairs:
			depth.append(pairs[value])
		elif value in pairs.values():
			if not depth or depth.pop() != value:
				raise DocumentationError("unbalanced @bounded field")
		elif value == "," and not depth:
			parts.append(stream[field_start:index])
			field_start = index + 1
	if depth:
		raise DocumentationError("unbalanced @bounded field")
	if field_start < len(stream):
		parts.append(stream[field_start:])
	fields = {}
	for part in parts:
		if len(part) < 3 or not part[0][1].isidentifier() or part[1][1] != ":":
			raise DocumentationError("@bounded fields must have a name and value")
		name = part[0][1]
		if name in fields:
			raise DocumentationError(f"duplicate @bounded field {name}")
		fields[name] = part[2:]
	return fields


def declared_bounds(sig):
	"""Read lexical budget fields on the declaration, without resolving or proving them."""
	stream = type_tokens(sig)
	values = [token[1] for token in stream]
	bounds = {}
	index = 0
	while index < len(values):
		if values[index] in ("export", "static", "virtual", "override", "implicit"):
			index += 1
			continue
		if values[index] != "@" or index + 1 >= len(values):
			break
		name = values[index + 1]
		index += 2
		while index + 1 < len(values) and values[index] == ":":
			name += ":" + values[index + 1]
			index += 2
		if index >= len(values) or values[index] != "(":
			if name == "bounded":
				raise DocumentationError("@bounded requires a budget argument list")
			continue
		end = after_group(values, index, "(", ")")
		if name == "bounded":
			fields = labeled_attribute_fields(stream[index + 1:end - 1])
			if not fields.keys() & {"time", "memory"}:
				raise DocumentationError("@bounded requires a time or memory budget")
			for field, value in fields.items():
				if field in bounds:
					raise DocumentationError(f"duplicate @bounded field {field}")
				if field in ("time", "memory"):
					if (
						len(value) < 4 or value[0][1] != "O" or value[1][1] != "("
						or after_group([token[1] for token in value], 1, "(", ")") != len(value)
						or value[-1][1] != ")"
					):
						raise DocumentationError(f"@bounded {field} requires O(...)")
					bounds[field] = " ".join(sig[value[0][2]:value[-1][3]].split())
				elif field == "sizes":
					if value[0][1] != "{" or value[-1][1] != "}":
						raise DocumentationError("@bounded sizes requires a record")
					bounds[field] = {
						name: "".join(token[1] for token in path)
						for name, path in labeled_attribute_fields(value[1:-1]).items()
					}
				else:
					raise DocumentationError(f"unknown @bounded field {field}")
		index = end
	return bounds


def requires_preprocessing(source, stream):
	"""Allow directory data splices inside arrays, never conditional declarations."""
	brackets = []
	previous = None
	for kind, text, start, end in stream:
		if kind != "code":
			continue
		if text == "[":
			brackets.append(previous == "@")
		elif text == "]" and brackets:
			brackets.pop()
		elif text == "#" and not source[source.rfind("\n", 0, start) + 1:start].strip():
			if not any(brackets) or not re.match(r'include[ \t]+directory\("[^"\n]+"\)[ \t]*(?:\n|$)', source[end:]):
				return True
		previous = text
	return False


def extract(source, path):
	if "///" not in source and "//!" not in source:
		return []
	try:
		stream = list(tokens(source))
	except DocumentationError as error:
		raise DocumentationError(f"{path}: {error}") from error
	if not any(token[0] == "doc" for token in stream):
		return []
	# Preprocessing needs target/compiler context; never publish inactive branches as APIs.
	if requires_preprocessing(source, stream):
		raise DocumentationError(f"{path}: preprocessed files require the future compiler-backed extractor")
	entries = []
	errors = []
	index = 0
	while index < len(stream):
		kind, text, start, _ = stream[index]
		if kind != "doc":
			index += 1
			continue
		line = source.count("\n", 0, start) + 1
		indent = source[source.rfind("\n", 0, start) + 1:start]
		marker = text[:3]
		lines = [text[3:].removeprefix(" ")]
		index += 1
		while index + 1 < len(stream) and stream[index][0] == "space" and stream[index][1].count("\n") == 1 and stream[index + 1][0] == "doc" and stream[index + 1][1].startswith(marker):
			continuation = stream[index + 1][2]
			prefix = source[source.rfind("\n", 0, continuation) + 1:continuation]
			if prefix != indent:
				errors.append(f"{path}:{line + len(lines)}: {marker} indentation must match the documentation block")
			lines.append(stream[index + 1][1][3:].removeprefix(" "))
			index += 2
		# Only explicitly tagged groups publish API entries. Plain declaration
		# documentation still belongs to EL, even without a website entry.
		if not any(re.match(r"^[ \t]*:[a-z]+(?=[ \t]|$)", line_text) for line_text in lines):
			continue
		try:
			entry = parse_comment(lines, line)
			if (entry["kind"] == "module") != (marker == "//!"):
				raise DocumentationError("use //! for module documentation and /// for declarations")
			entry.update(source=path, line=line)
			if entry["kind"] == "api":
				entry["signature"], entry["declaration_line"] = signature(source, stream, index, entry["name"])
				declaration = stream[index + (stream[index][0] == "space")][2]
				if source[source.rfind("\n", 0, declaration) + 1:declaration] != indent:
					raise DocumentationError("/// indentation must match its declaration")
				declared = re.search(r"\b(?:fn|class|interface|let|const|get|set|syntax|enum|data|macro)\s+(?:adjacent\s+(?:\([^)\n]*\)\s*)?)?(\w+)", entry["signature"])
				if declared and declared[1] != entry["name"].split("~")[0].split(".")[-1]:
					raise DocumentationError(":api name does not match the following declaration")
				entry["id"] = path.removesuffix(".el") + "::" + entry["name"]
				entry.update(declaration_metadata(entry["signature"], source, entry["declaration_line"], entry["name"]))
				bounds = declared_bounds(entry["signature"])
				if bounds:
					entry["bounds"] = bounds
				entry["initializer"] = initializer_expression(entry["signature"], source, entry["declaration_line"], entry["name"])
			else:
				entry["id"] = path.removesuffix(".el")
			examples = (section for section in entry["sections"] if section["tag"] == "example")
			for number, section in enumerate(examples, 1):
				section["id"] = f"{entry['id']}#example-{number}"
			entries.append(entry)
		except DocumentationError as error:
			# The next comment starts at a known token boundary even if this one failed.
			errors.append(f"{path}:{line}: {error} ({lines[0]})")
	if errors:
		raise DocumentationError("\n".join(errors))
	return entries



def documented_value_types(entries):
	candidates = {}
	for entry in entries:
		name = entry["name"].split("~")[0]
		if entry.get("value_type"):
			candidates.setdefault(name, set()).add(entry["value_type"])
		elif re.search(r"\b(fn|operator|get)\b", entry.get("signature", "")):
			if not re.search(r"\bget\s+\w+", entry["signature"]):
				name += "()"
			candidates.setdefault(name, set()).add(entry.get("return_type"))
	return {name: next(iter(types)) for name, types in candidates.items() if len(types) == 1 and None not in types}

def after_group(values, start, opening, closing):
	depth = 0
	for index in range(start, len(values)):
		depth += (values[index] == opening) - (values[index] == closing)
		if depth == 0:
			return index + 1
	return len(values)


def nominal_type(spelling):
	if not spelling:
		return None
	values = [value for kind, value, _, _ in tokens(spelling) if kind != "space"]
	if values and values[0].isidentifier():
		if len(values) == 1 or values[1] == "<" and values[-1] == ">" and after_group(values, 1, "<", ">") == len(values):
			return values[0]
	return None


def type_tokens(source):
	return [(kind, value, start, end) for kind, value, start, end in tokens(source) if kind in ("code", "literal")]


def expression_steps(stream, values, start, known, constructors):
	"""Yield each receiver type and the first token after its expression."""
	kind, value, _, _ = stream[start]
	position = start + 1
	literal_start = start
	if value == "lazy":
		literal_start = position
		if position < len(values) and values[position] == "(":
			literal_start = after_group(values, position, "(", ")")
	if kind == "literal" and value.lstrip("#").startswith('"'):
		name, result = None, "Text"
	elif values[literal_start:literal_start + 2] == ["@", "["]:
		name, result = None, "Sequence" if value == "lazy" else "Array"
		position = after_group(values, literal_start + 1, "[", "]")
	elif values[start:start + 2] == ["@", "("]:
		name, result = None, "Tensor"
		position = after_group(values, position, "(", ")")
	elif kind == "code" and value.isidentifier():
		name, result = value, None
	else:
		return
	while True:
		if name is not None:
			arguments = position
			if arguments < len(values) and values[arguments] == "<":
				arguments = after_group(values, arguments, "<", ">")
			if arguments < len(values) and values[arguments] == "(":
				if callable_type := known.get(name):
					yield callable_type, arguments
				result = known.get(name + "()")
				if name in constructors and (result is None or result == "type" and arguments != position):
					result = name
				position = after_group(values, arguments, "(", ")")
			else:
				result = known.get(name)
		yield result, position
		receiver = nominal_type(result)
		if not receiver or position + 1 >= len(values) or values[position] != "." or not values[position + 1].isidentifier():
			break
		name = receiver + "." + values[position + 1]
		position += 2


def simple_function_returns(source, stream, values, known, constructors, *, top_level=False):
	"""Infer nominal results from single-return or expression-bodied functions."""
	functions = {}
	annotations = {}
	depth = 0
	for index, token in enumerate(values[:-3]):
		depth += (token == "{") - (token == "}")
		if top_level and depth:
			continue
		if token != "fn" or not values[index + 1].isidentifier() or values[index + 2] != "(":
			continue
		name = values[index + 1] + "()"
		body = after_group(values, index + 2, "(", ")")
		if body >= len(values):
			continue
		if values[body] == ":":
			end = body + 2
			if end < len(values) and values[end] == "<":
				end = after_group(values, end, "<", ">")
			if end < len(values) and values[body + 1].isidentifier() and values[end] in ("{", "="):
				annotations.setdefault(name, []).append(source[stream[body + 1][2]:stream[end - 1][3]])
			else:
				annotations.setdefault(name, []).append(None)
		elif values[body:body + 2] == ["=", ">"]:
			functions.setdefault(name, []).append((body + 2, None))
		elif values[body:body + 2] == ["{", "return"]:
			functions.setdefault(name, []).append((body + 2, after_group(values, body, "{", "}") - 1))
		else:
			functions.setdefault(name, []).append((None, None))
	results = {name: types[0] for name, types in annotations.items() if name not in functions and types[0] and len(set(types)) == 1}
	while True:
		visible = (known | results)
		for name in functions.keys() - results.keys():
			visible.pop(name, None)
		resolved = {}
		for name, bodies in functions.items():
			if name in results:
				continue
			returns = set(annotations.get(name, ()))
			for start, closing in bodies:
				result = None
				if start is not None and start < len(values):
					for result, end in expression_steps(stream, values, start, visible, constructors):
						pass
					if result and end < len(values):
						if closing is not None and end < closing and values[end] == ";":
							end += 1
						if closing is not None and end != closing:
							result = None
						elif closing is None and values[end] not in (";", "}") and "\n" not in source[stream[end - 1][3]:stream[end][2]]:
							result = None
				returns.add(result)
			if len(returns) == 1 and None not in returns:
				resolved[name] = returns.pop()
		if not resolved:
			return results
		results.update(resolved)


def annotated_members(source, stream, values):
	positions = {token[2]: index for index, token in enumerate(stream)}
	code = type_tokens(source)
	results = {}
	for start, token in enumerate(values[:-2]):
		if token not in ("class", "interface") or not values[start + 1].isidentifier():
			continue
		name = values[start + 1]
		opening = start + 2
		while opening < len(values) and values[opening] not in ("{", "}", ";", "="):
			opening += 1
		if opening == len(values) or values[opening] != "{":
			continue
		end = after_group(values, opening, "{", "}") - 1
		position = opening + 1
		while position < end:
			kind = values[position]
			if kind in ("fn", "get", "let", "const") and values[position + 1].isidentifier():
				member = name + "." + values[position + 1]
				if kind == "fn":
					member += "()"
				try:
					sig, line = signature(source, stream, positions[code[position][2]])
				except DocumentationError:
					pass
				else:
					metadata = declaration_metadata(sig, source, line, member)
					results.setdefault(member, set()).add(metadata["return_type"] or metadata["value_type"])
			if kind in ("(", "[", "{"):
				position = after_group(values, position, kind, {"(": ")", "[": "]", "{": "}"}[kind])
			else:
				position += 1
	return {member: types.pop() for member, types in results.items() if len(types) == 1 and None not in types}

def infer_documented_returns(sources, entries, types):
	by_source = {}
	for entry in entries:
		if entry["kind"] == "api":
			by_source.setdefault(entry["source"], []).append(entry)
	constructors = {}
	for definition in types:
		constructors.setdefault(definition["source"], set()).add(definition["name"])
	module_returns = {}
	for path, declarations in by_source.items():
		candidates = [entry for entry in declarations if not entry.get("owner") and not entry.get("return_type")
			and re.search(r"\bfn\s+" + re.escape(entry["name"].split("~")[0]) + r"\s*\(", entry["signature"])]
		if not candidates and not any(entry.get("owner") for entry in declarations):
			continue
		source = sources[path]
		stream = type_tokens(source)
		values = [value if kind == "code" else "" for kind, value, _, _ in stream]
		results = simple_function_returns(source, stream, values,
			documented_value_types(declarations), constructors.get(path, set()), top_level=True)
		members = annotated_members(source, list(tokens(source)), values)
		if results or members:
			module_returns[path] = members | results
		for entry in candidates:
			value = results.get(entry["name"].split("~")[0] + "()")
			if value:
				entry["return_type"] = value
	return module_returns


def declares_instance(example, owner, known_types=None, member=None, constructors=()):
	"""Recognize local bindings and direct receiver expressions."""
	stream = type_tokens(example)
	values = [value if kind == "code" else "" for kind, value, _, _ in stream]
	constructors = set(constructors) | {owner}
	external_types = {}
	for kind, text, _, _ in tokens(example):
		if kind not in ("comment", "doc") or not (marker := EXTERNAL_DIRECTIVE.match(text)):
			continue
		try:
			external_types.update((name, expression) for name, expression, _ in external_declarations(marker[1]))
		except DocumentationError:
			continue  # The highlighter reports the malformed declaration.
	external_receivers = {name for name, value_type in external_types.items() if nominal_type(value_type) == owner}
	constructors.difference_update(external_types)
	known = {name: value for name, value in (known_types or {}).items() if name not in external_receivers}
	known.update((name, value_type) for name, value_type in external_types.items() if name not in external_receivers)
	known.update(simple_function_returns(example, stream, values, known, constructors))
	if any(nominal_type(value_type) == owner for _, _, value_type in inferred_bindings(example, stream, values, known, constructors)):
		return True
	if member and callback_uses_receiver(values, owner, member):
		return True
	for index, (_, value, _, _) in enumerate(stream):
		position = index + 1
		if value in ("let", "const") and position + 2 < len(values) and values[position].isidentifier():
			_, separator, instance_type = values[position:position + 3]
			if separator == ":" and instance_type == owner:
				equal = position + 3
				if equal < len(values) and values[equal] == "<":
					equal = after_group(values, equal, "<", ">")
				if equal + 1 < len(values) and values[equal] == "=" and values[equal + 1] not in external_receivers | {"nil"}:
					return True
		for result, end in expression_steps(stream, values, index, known, constructors):
			receiver = nominal_type(result)
			if receiver != owner and (receiver, owner) != ("Array", "DynamicArray"):
				continue
			if member and values[end:end + 2] == [".", member]:
				return True
			if member == "operator" and values[end:end + 1] == ["("]:
				return True
			if member == "constructor" and value == owner and values[end - 1:end] == [")"]:
				return True

	return False


def callback_uses_receiver(values, owner, member):
	"""Recognize member calls on an explicitly typed callback parameter."""
	for start in range(len(values) - 2):
		if values[start:start + 2] != ["fn", "("]:
			continue
		parameters = after_group(values, start + 1, "(", ")")
		if values[parameters:parameters + 1] != ["{"]:
			continue
		end = after_group(values, parameters, "{", "}")
		position = start + 2
		while position < parameters - 1:
			name = values[position]
			if name.isidentifier() and values[position + 1:position + 3] == [":", owner]:
				type_end = position + 3
				if values[type_end:type_end + 1] == ["<"]:
					type_end = after_group(values, type_end, "<", ">")
				if values[type_end:type_end + 1] in ([","], [")"]):
					if any(values[index:index + 3] == [name, ".", member] for index in range(parameters + 1, end - 2)):
						return True
			while position < parameters - 1 and values[position] != ",":
				group = {"(": ")", "<": ">", "[": "]", "{": "}"}.get(values[position])
				position = after_group(values, position, values[position], group) if group else position + 1
			position += 1
	return False


def inferred_bindings(source, stream, values, known, constructors):
	visible = dict(known)
	for index, value in enumerate(values[:-3]):
		if value not in ("let", "const") or values[index + 2] != "=" or not values[index + 1].isidentifier():
			continue
		name, start = values[index + 1], index + 3
		visible.pop(name, None)
		visible.pop(name + "()", None)
		result = None
		if values[start] in constructors and values[start + 1:start + 2] == ["<"]:
			end = after_group(values, start + 1, "<", ">")
			if values[end - 1:end] == [">"] and values[end:end + 1] != ["("]:
				result = "type"
		if result is None:
			for result, end in expression_steps(stream, values, start, visible, constructors):
				pass
		if not result:
			continue
		if end < len(values) and values[end] not in (";", "}"):
			if "\n" not in source[stream[end - 1][3]:stream[end][2]] or values[end] in ('+', '-', '*', '/', '%', '^', '&', '|', '.', '?'):
				continue
		if result == "type" and values[start] in constructors:
			visible[name + "()"] = values[start]
		else:
			visible[name] = result
		yield stream[index + 1][2], name, result


def class_example_sections(entries):
	"""Use the first owner example in the same source module as member setup."""
	setups = {}
	for entry in entries:
		if entry["kind"] != "api" or entry.get("owner"):
			continue
		name = entry["name"].split("~")[0]
		declaration = entry.get("signature", "")
		nominal = re.search(r"\b(?:class|interface|enum|data)\s+" + re.escape(name) + r"\b", declaration)
		if not nominal and entry.get("value_type") != "type" and entry.get("return_type") != "type":
			continue
		for section in entry.get("sections", ()):
			if section["tag"] == "example":
				setups.setdefault((entry["source"], name), section)
				break
	return setups


def class_example_setups(entries):
	return {key: section["code"] for key, section in class_example_sections(entries).items()}


def validate_member_examples(entries, types, module_returns=None):
	owners = {definition["name"] for definition in types}
	known_types = documented_value_types(entries)
	module_returns = module_returns or {}
	module_entries = {}
	for entry in entries:
		module_entries.setdefault(entry["source"], []).append(entry)
	module_hints = {path: documented_value_types(items) for path, items in module_entries.items()}
	setups = class_example_sections(entries)
	issues = []
	for entry in entries:
		owner = entry.get("owner")
		if owner not in owners:
			continue
		declaration = entry["signature"]
		if re.search(r"\bstatic\b", declaration) or not re.search(r"\b(fn|get|set|operator|constructor)\b", declaration):
			continue
		member = entry["name"].split("~")[0].rsplit(".", 1)[-1]
		setup = setups.get((entry["source"], owner))
		hints = known_types | module_hints[entry["source"]] | module_returns.get(entry["source"], {})
		for section in entry["sections"]:
			if section["tag"] != "example" or declares_instance(section["code"], owner, hints, member, owners):
				continue
			if setup and declares_instance(setup["code"] + "\n" + section["code"], owner, hints, member, owners):
				section["setup_example"] = setup["id"]
			else:
				issues.append(f"{entry['source']}:{section['source_line']}: {entry['name']} example {section['value']!r} must use a local {owner} instance")
	if issues:
		raise DocumentationError("\n".join(issues))


def validate_module_docs(entries):
	module_sources = {entry["source"] for entry in entries if entry["kind"] == "module"}
	missing = {}
	for entry in entries:
		if entry["kind"] == "api" and entry["source"] not in module_sources:
			missing.setdefault(entry["source"], entry["line"])
	if missing:
		raise DocumentationError("\n".join(
			f"{path}:{line}: documented API requires a //! :module comment"
			for path, line in missing.items()))


def collect(root):
	stdlib = root / "src" / "stdlib"
	if not stdlib.is_dir():
		raise DocumentationError(f"missing source directory: {stdlib}")
	entries = []
	files = []
	sources = {}
	errors = []
	for path in sorted(stdlib.rglob("*.el")):
		data = path.read_bytes()
		relative = path.relative_to(stdlib).as_posix()
		files.append({"path": relative, "sha256": hashlib.sha256(data).hexdigest()})
		sources[relative] = data.decode("utf-8-sig").replace("\r\n", "\n")
		try:
			entries.extend(extract(sources[relative], relative))
		except DocumentationError as error:
			errors.append(str(error))
	if errors:
		raise DocumentationError("\n".join(errors))
	validate_module_docs(entries)
	identities = set()
	for entry in entries:
		if entry["id"] in identities:
			raise DocumentationError(f"duplicate documentation id: {entry['id']}")
		identities.add(entry["id"])
	for entry in entries:
		for section in entry["sections"]:
			if section["tag"] == "see" and section["value"] not in identities:
				raise DocumentationError(f"{entry['source']}:{entry['line']}: unknown :see {section['value']}")
	documented = {entry['source'] for entry in entries}
	digest = hashlib.sha256(json.dumps(files, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
	environment, exports = prelude_environment(sources, entries)
	types = type_index(sources, entries)
	module_returns = infer_documented_returns(sources, entries, types)
	validate_member_examples(entries, types, module_returns)
	parameters = lexical_type_scopes(sources, entries, types)
	return {"environment": environment, "exports": exports, "types": types, "module_return_types": module_returns, "type_parameters": parameters, "source_digest": digest, "files": [file for file in files if file['path'] in documented], "entries": entries, "coverage": {"source_files": len(files), "documented_files": len(documented), "documented_apis": sum(entry['kind'] == 'api' for entry in entries)}}


def anchor(identity):
	return "api-" + hashlib.sha256(identity.encode()).hexdigest()[:20]


def page_path(source):
	return "modules/" + source.removesuffix(".el") + ".md"


def readable_signature(signature_text):
	"""Keep the declaration readable while retaining long attribute data separately."""
	stream = [(text, start, end) for kind, text, start, end in tokens(signature_text) if kind not in ("space", "comment", "doc")]
	removed = []
	index = 0
	while index + 1 < len(stream):
		if stream[index][0] != "@" or not re.fullmatch(r'\w+', stream[index + 1][0]):
			index += 1
			continue
		begin = stream[index][1]
		index += 2
		while index + 1 < len(stream) and stream[index][0] == ":" and re.fullmatch(r'\w+', stream[index + 1][0]):
			index += 2
		if index >= len(stream) or stream[index][0] != "(":
			continue
		depth = 0
		while index < len(stream):
			text, _, end = stream[index]
			if text == "(": depth += 1
			elif text == ")": depth -= 1
			index += 1
			if depth == 0:
				if signature_text[begin:end].count("\n") > 4:
					removed.append((begin, end))
				break
	if not removed:
		return signature_text
	pieces, cursor = [], 0
	for start, end in removed:
		pieces.append(signature_text[cursor:start])
		cursor = end
	pieces.append(signature_text[cursor:])
	return "".join(pieces).strip()


def render(model, source_url=SOURCE_URL):
	pages = {}
	grouped = {}
	by_id = {entry["id"]: entry for entry in model["entries"]}
	for entry in model["entries"]:
		grouped.setdefault(entry["source"], []).append(entry)
	index = ["# 标准库 API 参考", "", "由 EL 源码中的文档注释生成。仅列出已标注接口；示例预期结果由作者提供，尚未运行验证。", "", "[结构化文档数据](api.json)", ""]
	coverage = model["coverage"]
	index += [f"已标注文档的文件：{coverage['documented_files']} / {coverage['source_files']}；API 条目：{coverage['documented_apis']}。此比例不是公开 API 覆盖率。", ""]
	index += ["[按模块查找](modules.md) · [按符号查找](symbols.md) · [默认环境](environment.md) · [类型定义](types.md)", "", "## 按库分类", "", "| 库 | 已标注模块 | API 条目 |", "| --- | ---: | ---: |"]
	categories = {}
	for source, entries in grouped.items():
		categories.setdefault(source.split('/')[0] if '/' in source else 'root', {})[source] = entries
	module_index = ["# 标准库模块索引", "", "按源码路径排列，仅包含已标注文档的模块。[按库分类](index.md) · [符号索引](symbols.md)", ""]
	for category, modules in sorted(categories.items()):
		count = sum(entry['kind'] == 'api' for entries in modules.values() for entry in entries)
		index.append(f"| [{category}](categories/{category}.md) | {len(modules)} | {count} |")
		category_lines = [f"# {category}", "", "[标准库分类](../index.md) · [模块索引](../modules.md) · [符号索引](../symbols.md)", "", "本页按源码模块组织已标注接口；未标注部分不在此列表中。", "", "| 模块 | 接口 |", "| --- | --- |"]
		module_index += [f"## {category}", ""]
		for source, entries in sorted(modules.items()):
			path = page_path(source)
			apis = [entry for entry in entries if entry['kind'] == 'api']
			links = '、'.join(f"[{entry['name']}](../{path}#{anchor(entry['id'])})" for entry in apis) or '模块说明'
			category_lines.append(f"| [{source}](../{path}) | {links} |")
			module_index.append(f"- [{source}]({path})（{len(apis)} 个 API）")
		module_index.append("")
		pages[f"categories/{category}.md"] = '\n'.join(category_lines) + '\n'
	symbols = ["# 标准库符号索引", "", "按文档名字排序；成员使用限定名，重载保留标签。索引只覆盖已标注接口，不代表编译器解析后的全部导出集合。", "", "[库分类](index.md) · [模块索引](modules.md)", "", "| 符号 | 模块 |", "| --- | --- |"]
	for entry in sorted((entry for entry in model['entries'] if entry['kind'] == 'api'), key=lambda entry: (entry['name'].casefold(), entry['source'])):
		symbols.append(f"| [{entry['name']}]({page_path(entry['source'])}#{anchor(entry['id'])}) | `{entry['source']}` |")
	pages['modules.md'] = '\n'.join(module_index) + '\n'
	pages['symbols.md'] = '\n'.join(symbols) + '\n'
	environment = ["# 默认环境", "", "由标准库入口的显式重导出生成。同名函数按模块列出候选签名，其余无法确定的来源留空。", "", "按名称首字母分组。此表仅提取词法信息，实际可用的重载由编译器根据目标和实参选择。", ""]

	def environment_row(item):
		entry = by_id.get(item["id"])
		if entry:
			declaration = f"[{item['source']}:{item['line']}]({page_path(item['source'])}#{anchor(item['id'])})"
			summary = entry["sections"][0]["markdown"].replace("\n", " ").replace("|", "\\|")
		elif item["source"]:
			url = source_url.rstrip("/") + "/" + quote(item["source"], safe="/") + f"#L{item['line']}"
			declaration = f"[{item['source']}:{item['line']}]({url})"
			summary = "未标注文档"
			if item.get("value_type"):
				summary += f"；词法类型：`{item['value_type']}`"
		elif item.get("documented"):
			declaration, summary = "—", "有多条 API 文档，具体来源取决于重载或目标"
		else:
			declaration, summary = "—", "来源未解析或有歧义"
		for sig in item.get("signatures", [item.get("signature")]):
			if sig:
				signature_text = sig.replace("`", "\\`").replace("|", "\\|").replace("\n", " ")
				declaration += f"<br>`{signature_text}`"
		return declaration, summary

	current_initial = None
	# Keep long tables in separate search fields without changing symbol anchors.
	rows_per_section = 400
	for item in model.get("environment", []):
		initial = item["name"][0].upper() if item["name"][0].isalpha() else "#"
		if initial != current_initial:
			if current_initial is not None:
				environment.append("")
			environment += [f"## {initial}", ""]
			current_initial = initial
			rows = 0
		elif rows == rows_per_section:
			environment += ["", f"### 从 `{item['name']}` 起", ""]
			rows = 0
		if rows == 0:
			environment += ["| 名字 | 声明 | 说明 |", "| --- | --- | --- |"]
		rows += 1

		if sources := item.get("function_sources"):
			columns = [environment_row(candidate) for candidate in sources]
			declaration = "<br><br>".join(column[0] for column in columns)
			summary = "<br><br>".join(column[1] for column in columns)
		else:
			declaration, summary = environment_row(item)
		environment.append(f"| <span id=\"{anchor(item['name'])}\"></span>`{item['name']}` | {declaration} | {summary} |")
	pages["environment.md"] = "\n".join(environment) + "\n"
	type_groups = {}
	for definition in model.get("types", []):
		type_groups.setdefault((definition["source"], definition["name"], definition.get("anchor")), []).append(definition)
	type_lines = ["# 类型定义索引", "", "由源码声明词法提取；类型工厂及绑定分别列出。未执行或验证类型表达式。", ""]
	for (source, name, custom_anchor), group in sorted(type_groups.items(), key=lambda item: (item[0][0], item[0][1], item[0][2] or "")):
		identity = source.removesuffix(".el") + "::" + name
		type_lines += [f"## {name} · {source} {{#{custom_anchor or anchor(identity)}}}", ""]
		for definition in group:
			if definition.get("conditional"):
				type_lines += ["来源选择规则；条件未执行，分支未选定。", ""]
			url = source_url.rstrip("/") + "/" + quote(source, safe="/") + f"#L{definition['line']}"
			type_lines += [f"[源码 {source}:{definition['line']}]({url})", "", "```el-signature", definition["signature"] + (" = " + definition["initializer"] if definition["initializer"] is not None else ""), "```", ""]
			if definition["id"]:
				type_lines += [f"[API 文档]({page_path(source)}#{anchor(definition['id'])})", ""]
		for entry in model["entries"]:
			if entry["source"] != source or entry["kind"] != "api" or entry["name"].split("~")[0] != name:
				continue
			if any(item["id"] == entry["id"] for item in group): continue
			if not re.search(r"\bfn\s+" + re.escape(name) + r"\b", entry["signature"]): continue
			type_lines += [f"[同名函数 API]({page_path(source)}#{anchor(entry['id'])})", "", "```el-signature", entry["signature"], "```", ""]
	for item in model.get("type_parameters", []):
		label = "类型参数" if item["kind"] == "type" else "值参数"
		type_lines += [f"## {item['name']} · {item['source']} {{#{item['anchor']}}}", "", f"{label}，位于 `{item['source']}:{item['line']}`。", "", "```el-signature", item["signature"], "```", ""]
	pages["types.md"] = "\n".join(type_lines)
	labels = {"param": "参数", "returns": "返回值", "throws": "失败与异常", "note": "注意", "example": "示例"}
	for source, entries in grouped.items():
		path = page_path(source)
		lines = [f"# {source}", "", "本页由源码注释生成；示例未运行验证。", ""]
		category = source.split('/')[0] if '/' in source else 'root'
		links = [f"[{title}]({posixpath.relpath(target, posixpath.dirname(path))})" for title, target in (("库分类", f"categories/{category}.md"), ("模块索引", "modules.md"), ("符号索引", "symbols.md"))]
		lines += [' · '.join(links), ""]
		members = [entry for entry in entries if entry.get("owner")]
		if members:
			lines += ["## 成员总览", ""]
			for entry in members:
				lines.append(f"- [{entry['name']}](#{anchor(entry['id'])})")
			lines.append("")
		families = {}
		for entry in entries:
			if entry["kind"] == "api" and "~" in entry["name"]:
				families.setdefault(entry["id"].split("~")[0], []).append(entry)
		emitted = set()
		for entry in entries:
			family = entry["id"].split("~")[0]
			if family in families and family not in emitted and family not in by_id:
				lines += [f'<span id="{anchor(family)}"></span>', ""]
				emitted.add(family)
			line = entry.get("declaration_line", entry["line"])
			url = source_url.rstrip("/") + "/" + quote(source, safe="/") + f"#L{line}"
			lines += [f"## {entry['name']} {{#{anchor(entry['id'])}}}", "", f"源码：`src/stdlib/{source}:{line}` · [在 GitHub 查看源码]({url})", ""]
			lines += [entry["sections"][0]["markdown"], ""]
			if "signature" in entry:
				display = entry["signature"]
				if entry.get("initializer") is not None:
					display += " = " + entry["initializer"]
				concise = readable_signature(display)
				lines += ["```el-signature", concise, "```", ""]
				if concise != display:
					lines += ['??? note "完整声明与属性"', "", "\t```el-signature", *["\t" + line for line in display.splitlines()], "\t```", ""]
			for field, label in (("value_type", "类型"), ("return_type", "返回类型")):
				expression = entry.get(field)
				if not expression: continue
				pieces, offset, unresolved = [], 0, []
				for ref in entry.get("type_references", {}).get(field, []):
					pieces.append(expression[offset:ref["start"]])
					target = ref["target"]
					if target:
						if target["type"] == "builtin":
							link = posixpath.relpath("../../" + target["path"], posixpath.dirname(path))
						else:
							link = posixpath.relpath(target["path"], posixpath.dirname(path))
						if target["fragment"]: link += "#" + target["fragment"]
						pieces.append(f"[`{ref['name']}`]({link})")
					else:
						pieces.append(f"`{ref['name']}`")
						unresolved.append(ref["name"])
					offset = ref["end"]
				pieces.append(expression[offset:])
				lines += [f"**{label}**：" + "".join(pieces), ""]
				if unresolved: lines += ["未解析：" + "、".join(f"`{name}`" for name in dict.fromkeys(unresolved)), ""]
			if bounds := entry.get("bounds"):
				costs = [f"{label} `{bounds[field]}`" for field, label in (("time", "时间"), ("memory", "空间")) if field in bounds]
				lines += ["**复杂度预算（声明值，未验证）**：" + "；".join(costs), ""]
				if sizes := bounds.get("sizes"):
					lines += ["规模：" + "、".join(f"`{name} = {path}`" for name, path in sizes.items()), ""]
			for section in entry["sections"]:
				tag, value = section["tag"], section["value"]
				if tag == "description":
					continue
				if tag == "see":
					target = by_id[value]
					# Relative links work both in MkDocs and standalone Markdown.
					link = posixpath.relpath(page_path(target["source"]), posixpath.dirname(path))
					lines += [f"参见：[{value}]({link}#{anchor(value)})", ""]
				elif tag == "example":
					lines += [f"### 示例：{value}", ""]
				elif tag != "description":
					lines += [f"**{labels[tag]}**：{value}", ""]
				if section["markdown"]:
					lines += [section["markdown"], ""]
		pages[path] = "\n".join(lines).rstrip() + "\n"
	pages["index.md"] = "\n".join(index) + "\n"
	pages["api.json"] = json.dumps(model, ensure_ascii=False, indent="\t") + "\n"
	return pages


def write_pages(output, pages, check=False):
	"""Own only manifest-listed files; refuse overwriting handwritten content."""
	manifest = output / ".generated.json"
	previous = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
	for name, digest in previous.items():
		path = output / name
		if Path(name).is_absolute() or ".." in Path(name).parts or not path.resolve().is_relative_to(output.resolve()):
			raise DocumentationError("unsafe generated manifest path")
		if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() != digest:
			raise DocumentationError(f"generated file was edited: {path}")
	changed = set(previous) != set(pages)
	for name, content in pages.items():
		path = output / name
		if not path.resolve().is_relative_to(output.resolve()):
			raise DocumentationError(f"output escapes destination: {path}")
		if path.exists() and name not in previous:
			raise DocumentationError(f"refusing to overwrite unowned file: {path}")
		changed |= not path.exists() or path.read_bytes() != content.encode()
	if check:
		if changed:
			raise DocumentationError("generated documentation is stale; regenerate it")
		return
	for name, content in pages.items():
		path = output / name
		if not path.exists() or path.read_bytes() != content.encode():
			atomic_write(path, content)
	for name in previous.keys() - pages.keys():
		(output / name).unlink(missing_ok=True)
	digests = {name: hashlib.sha256(content.encode()).hexdigest() for name, content in pages.items()}
	atomic_write(manifest, json.dumps(digests, indent="\t") + "\n")


def atomic_write(path, content):
	path.parent.mkdir(parents=True, exist_ok=True)
	with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temporary:
		temporary.write(content.encode("utf-8"))
		temporary_path = Path(temporary.name)
	try:
		temporary_path.replace(path)
	finally:
		temporary_path.unlink(missing_ok=True)


def main():
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--el-root", type=Path, required=True, help="EL checkout containing src/stdlib")
	parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "docs/stdlib/api")
	parser.add_argument("--check", action="store_true", help="check generated files without writing")
	parser.add_argument("--source-url", default=SOURCE_URL, help="GitHub blob URL prefix for src/stdlib (default: EL master)")
	args = parser.parse_args()
	try:
		model = collect(args.el_root.resolve())
		if not model["entries"]:
			raise DocumentationError("no documentation comments found")
		write_pages(args.output.resolve(), render(model, args.source_url), args.check)
		print(json.dumps(model["coverage"], ensure_ascii=False))
	except (DocumentationError, OSError, UnicodeError) as error:
		print(error, file=sys.stderr)
		return 1
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
