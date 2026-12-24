import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import markdown

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stdlib_docs import DocumentationError, collect, declares_instance, extract, render, write_pages


DOCUMENT = '''/// :api increment
/// Add one.
/// :param value Input number.
/// :returns The incremented number.
/// :example Increment a number
/// \t:el
/// \t\tconsole.stdout.writeLine(increment(2))
/// \t:text
/// \t\t3
export fn increment(value: Number): Number => value + 1
'''


class ExtractionTests(unittest.TestCase):
	def test_collect_reports_independent_errors_in_source_order(self):
		with tempfile.TemporaryDirectory() as directory:
			root = Path(directory)
			stdlib = root / "src/stdlib"
			stdlib.mkdir(parents=True)
			(stdlib / "b.el").write_text("/// :api bad\n/*", encoding="utf8")
			(stdlib / "a.el").write_text(
				"/// :api first\n/// Missing example.\nexport fn first() {}\n"
				+ DOCUMENT.replace(":api increment", ":api second"), encoding="utf8")
			with self.assertRaises(DocumentationError) as caught:
				collect(root)
			self.assertEqual(str(caught.exception).splitlines(), [
				"a.el:1: each API requires a concrete :example (:api first)",
				"a.el:4: :api name does not match the following declaration (:api second)",
				"b.el: unterminated block comment",
			])

	def test_lexical_type_and_owner_metadata(self):
		variable = DOCUMENT.replace(":api increment", ":api console").replace("export fn increment(value: Number): Number => value + 1", "export const console = ConsoleFacade()")
		entry, = extract(variable, "console.el")
		self.assertEqual(entry["value_type"], "ConsoleFacade")
		self.assertIsNone(entry["owner"])
		typed = variable.replace("console = ConsoleFacade()", "console: ConsoleFacade = makeConsole()")
		self.assertEqual(extract(typed, "console.el")[0]["value_type"], "ConsoleFacade")
		member = DOCUMENT.replace(":api increment", ":api ConsoleFacade.stdout").replace("export fn increment(value: Number): Number => value + 1", "get stdout(): ConsolePort { return this.output }")
		entry, = extract(member, "console.el")
		self.assertEqual((entry["owner"], entry["return_type"]), ("ConsoleFacade", "ConsolePort"))
		unknown = variable.replace("ConsoleFacade()", "makeConsole().value")
		self.assertIsNone(extract(unknown, "console.el")[0]["value_type"])

	def test_return_annotation_ignores_callback_parameter(self):
		source = DOCUMENT.replace("export fn increment(value: Number): Number => value + 1", "export fn increment(callback: fn(): Number) { return callback() }")
		self.assertIsNone(extract(source, "math.el")[0]["return_type"])
		source = source.replace("callback: fn(): Number) {", "callback: fn(): Number): Text {")
		self.assertEqual(extract(source, "math.el")[0]["return_type"], "Text")

	def test_initializer_balanced_multiline_and_uncertain(self):
		prefix = DOCUMENT.replace(":api increment", ":api value").replace("export fn increment(value: Number): Number => value + 1", "export const value = @{\n name: \"a; }\",\n nested: @[1, 2]\n}\n")
		entry, = extract(prefix, "sample.el")
		self.assertEqual(entry["initializer"], '@{\n name: "a; }",\n nested: @[1, 2]\n}')
		entry, = extract(prefix.replace('@{\n name: "a; }",\n nested: @[1, 2]\n}', 'make(\n 1, 2\n)'), "sample.el")
		self.assertEqual(entry["initializer"], 'make(\n 1, 2\n)')
		entry, = extract(prefix.replace('@{\n name: "a; }",\n nested: @[1, 2]\n}', 'first +\n second'), "sample.el")
		self.assertIsNone(entry["initializer"])

	def test_module_documentation(self):
		entry, = extract("//! :module Math\n//! Number utilities.\n", "math.el")
		self.assertEqual(entry["kind"], "module")
		self.assertEqual(entry["id"], "math")
		with self.assertRaisesRegex(DocumentationError, "use //!"):
			extract("/// :module Math\n/// Number utilities.\n", "math.el")

	def test_module_title_can_stand_alone(self):
		entry, = extract("//! :module Read text files\n", "reader.el")
		self.assertEqual(entry["name"], "Read text files")
		self.assertEqual(entry["sections"][0]["markdown"], "")
		with self.assertRaisesRegex(DocumentationError, "a description is required"):
			extract(DOCUMENT.replace("/// Add one.\n", ""), "math.el")

	def test_signature_and_example(self):
		entry, = extract(DOCUMENT, "math.el")
		self.assertEqual(entry["signature"], "export fn increment(value: Number): Number")
		self.assertEqual(entry["id"], "math::increment")
		self.assertEqual(entry["declaration_line"], 10)
		self.assertEqual(entry["sections"][-1]["expected_stdout"], "3\n")
		self.assertEqual(entry["sections"][-1]["markdown"], "```el\nconsole.stdout.writeLine(increment(2))\n```\n\n```text\n3\n```")
		self.assertEqual(entry["sections"][-1]["verification"], "not-run")

	def test_literals_and_ordinary_comments_are_not_documentation(self):
		for source in [
			'let text = "/// :api fake"',
			'let text = ##"\n/// :api fake\n"##',
			'/*\n/// :api fake\n*/',
			'let text = `\n/// :api fake\n${`nested ${"text"}`}\n`',
			'export /[///]+/ from "file:./other.el"',
			'fn f() {} /// :api fake',
		]:
			with self.subTest(source=source):
				self.assertEqual(extract(source, "sample.el"), [])

	def test_multiline_signature_with_attributes_and_defaults(self):
		source = DOCUMENT.replace("export fn increment(value: Number): Number => value + 1", '@bounded(time: O(1))\nexport fn increment(\n\tvalue = @{ number: 2 }\n): Number { return value.number + 1 }')
		entry, = extract(source, "math.el")
		self.assertTrue(entry["signature"].endswith("): Number"))
		self.assertIn('@bounded(time: O(1))', entry["signature"])

	def test_declared_complexity_splits_groups_and_accumulates_fields(self):
		source = DOCUMENT.replace("export fn", (
			'@other(value: "@bounded(time: O(fake))", fields: @{ time: O(fake) })\n'
			'@bounded(sizes: {n: values.count, m: matrix.shape.width},\n'
			'	time: O(n * log(m) + (n + m)^2),)\n'
			'export @bounded(memory: O(1)) fn'
		))
		entry, = extract(source, "sample.el")
		self.assertEqual(entry["bounds"], {
			"sizes": {"n": "values.count", "m": "matrix.shape.width"},
			"time": "O(n * log(m) + (n + m)^2)",
			"memory": "O(1)",
		})

	def test_complexity_does_not_publish_defaults_or_nested_syntax(self):
		source = DOCUMENT.replace("export fn", '@custom("@bounded(time: O(1))")\nexport fn')
		source = source.replace("value: Number", 'value: Number = @bounded(time: O(1)) () => 1')
		entry, = extract(source, "sample.el")
		self.assertNotIn("bounds", entry)

	def test_legacy_complexity_comment_is_no_longer_a_tag(self):
		source = DOCUMENT.replace("/// Add one.", "/// Add one.\n/// :complexity O(1)")
		with self.assertRaisesRegex(DocumentationError, "unknown documentation tag :complexity"):
			extract(source, "sample.el")

	def test_invalid_budget_fields_fail(self):
		for attribute in (
			'@bounded(time: "O(1)")',
			'@bounded(time: O(1), time: O(n))',
			'@bounded(sizes: {n: value.count})',
			'@bounded(memory: O(1), unknown: O(1))',
		):
			with self.subTest(attribute=attribute), self.assertRaisesRegex(DocumentationError, "sample.el:1: .*@bounded"):
				extract(DOCUMENT.replace("export fn", attribute + "\nexport fn"), "sample.el")

	def test_syntax_declaration(self):
		source = DOCUMENT.replace("export fn increment(value: Number): Number => value + 1", 'export syntax increment { category: Expr }')
		entry, = extract(source, "syntax.el")
		self.assertEqual(entry["signature"], "export syntax increment")

	def test_bad_comments_fail_with_location(self):
		for source in [DOCUMENT.replace(":returns", ":returnz"), DOCUMENT.replace("/// Add one.", "///"), DOCUMENT[:DOCUMENT.index("export fn")], DOCUMENT.replace("/// :api increment", "/// missing marker"), DOCUMENT.replace("/// \t:text", "/// \t:unknown")]:
			with self.subTest(source=source), self.assertRaisesRegex(DocumentationError, "math.el:1:"):
				extract(source, "math.el")

	def test_rejects_misaligned_doc_comment_inside_an_example(self):
		source = "class Window {\n" + "".join("\t" + line for line in DOCUMENT.splitlines(keepends=True)) + "}\n"
		source = source.replace("\t/// \t\tconsole.stdout", "/// \t\t// @external window: Window\n\t/// \t\tconsole.stdout")
		with self.assertRaisesRegex(DocumentationError, r"window.el:8: /// indentation"):
			extract(source, "window.el")

	def test_misaligned_comment_preserves_earlier_diagnostics(self):
		source = "/// :api first\n/// Missing example.\nexport fn first() {}\n"
		source += DOCUMENT.replace("/// Add one.", "\t/// Add one.")
		with self.assertRaises(DocumentationError) as caught:
			extract(source, "sample.el")
		first, second = str(caught.exception).splitlines()
		self.assertIn("sample.el:1: each API", first)
		self.assertIn("sample.el:5: /// indentation", second)

	def test_preprocessing_is_rejected(self):
		with self.assertRaisesRegex(DocumentationError, "preprocessed"):
			extract("#if FLAG\n" + DOCUMENT + "#endif\n", "math.el")

	def test_array_data_include_does_not_hide_following_declarations(self):
		include = '#include directory("./data")\n'
		source = "const values = @[\n" + include + "]\n" + DOCUMENT
		self.assertEqual(extract(source, "math.el")[0]["name"], "increment")
		with self.assertRaisesRegex(DocumentationError, "preprocessed"):
			extract(include + DOCUMENT, "math.el")
		for directive in ("#if FLAG\n", "#include other\n"):
			with self.subTest(directive=directive), self.assertRaisesRegex(DocumentationError, "preprocessed"):
				extract(source.replace(include, directive), "math.el")

	def test_reexport_binds_only_the_public_name(self):
		signature = 'export { addOne as increment, count } from "file:./impl.el"'
		source = DOCUMENT.split("export fn")[0] + signature + "\nexport fn unrelated() {}\n"
		self.assertEqual(extract(source, "math.el")[0]["signature"], signature)
		with self.assertRaisesRegex(DocumentationError, "does not match"):
			extract(source.replace(":api increment", ":api addOne"), "math.el")

	def test_generic_factory_default_keeps_the_return_type(self):
		sig = "export fn Box<T: type, storage: type = Array<T>>: type"
		source = DOCUMENT.split("export fn")[0].replace(":api increment", ":api Box") + sig + " {}\n"
		entry = extract(source, "box.el")[0]
		self.assertEqual(entry["signature"], sig)
		self.assertEqual(entry["return_type"], "type")

	def test_mismatched_name_is_rejected(self):
		with self.assertRaisesRegex(DocumentationError, "does not match"):
			extract(DOCUMENT.replace(":api increment", ":api missing"), "math.el")

	def test_cannot_bind_across_other_statements(self):
		for prefix in ('export { x } from "x"\n', 'export x as y from "x"\n', 'other()\n'):
			with self.subTest(prefix=prefix), self.assertRaises(DocumentationError):
				extract(DOCUMENT.replace("export fn", prefix + "export fn"), "math.el")

	def test_unterminated_block_cannot_create_docs(self):
		with self.assertRaisesRegex(DocumentationError, "block comment"):
			extract("/*\n" + DOCUMENT, "math.el")

	def test_example_tags_are_literal_inside_fences(self):
		entry, = extract(DOCUMENT.replace("/// \t\tconsole.stdout", "/// \t\t:unknown\n/// \t\tconsole.stdout"), "math.el")
		self.assertIn(":unknown", entry["sections"][-1]["code"])


class GenerationTests(unittest.TestCase):
	def setUp(self):
		self.temporary = tempfile.TemporaryDirectory()
		self.addCleanup(self.temporary.cleanup)
		self.root = Path(self.temporary.name)
		self.stdlib = self.root / "src/stdlib"
		self.stdlib.mkdir(parents=True)
		self.write_document("math.el", DOCUMENT, encoding="utf-8")
		self.output = self.root / "docs"

	def write_document(self, name, source, encoding="utf-8"):
		(self.stdlib / name).write_text(source.rstrip() + "\n\n//! :module Sample\n//! Sample utilities.\n", encoding=encoding)

	def test_budget_is_rendered_as_an_unverified_declaration(self):
		source = DOCUMENT.replace("export fn", "@bounded(time: O(n), sizes: {n: value.count})\nexport fn")
		self.write_document("math.el", source)
		pages = render(collect(self.root))
		model = json.loads(pages["api.json"])
		entry = next(entry for entry in model["entries"] if entry["kind"] == "api")
		self.assertEqual(entry["bounds"], {"time": "O(n)", "sizes": {"n": "value.count"}})
		self.assertIn("**复杂度预算（声明值，未验证）**：时间 `O(n)`", pages["modules/math.md"])
		self.assertIn("规模：`n = value.count`", pages["modules/math.md"])
		self.assertNotIn("空间 `O(n)`", pages["modules/math.md"])

	def test_documented_members_require_module_documentation(self):
		(self.stdlib / "math.el").write_text(DOCUMENT, encoding="utf-8")
		with self.assertRaisesRegex(DocumentationError, r"math.el:1: .*//! :module"):
			collect(self.root)

	def test_member_example_requires_its_own_instance(self):
		source = DOCUMENT.replace(":api increment", ":api Window.every").replace("export fn increment(value: Number): Number => value + 1", "fn every() {}")
		bad = source.replace("console.stdout.writeLine(increment(2))", "// @external window: Window\n/// \t\twindow.every()")
		owner = "export class Window {\n"
		make_class = lambda doc: owner + "".join("\t" + line for line in doc.splitlines(keepends=True)) + "}\n"
		self.write_document("math.el", make_class(bad))
		with self.assertRaisesRegex(DocumentationError, r"Window\.every .*must use a local Window instance"):
			collect(self.root)
		good = bad.replace("// @external window: Window", "let window = Window()")
		self.write_document("math.el", make_class(good))
		self.assertEqual(collect(self.root)["coverage"]["documented_apis"], 1)

	def test_inline_receivers_count_as_instances(self):
		self.assertTrue(declares_instance('console.stdout.writeLine(@[10, 20, 30].count)', "Array", member="count"))
		self.assertTrue(declares_instance('lazy @[1, 2, 3].take(2)', "Sequence", member="take"))
		self.assertTrue(declares_instance('let matrix = @(1, 2; 3, 4)\nmatrix.transpose()', "Tensor", member="transpose"))
		self.assertTrue(declares_instance('"report.txt".endsWith(".txt")', "Text", member="endsWith"))
		self.assertTrue(declares_instance('Random(72).shuffle(values)', "Random", member="shuffle"))
		self.assertTrue(declares_instance('let scores = Map<key: Text, value: Number>()', "Map", {"Map()": "type"}))
		self.assertFalse(declares_instance('"window".count', "Window", member="count"))
		self.assertFalse(declares_instance('// @external window: Window\nwindow.every(1000, tick => nil)', "Window", member="every"))
		self.assertFalse(declares_instance('// @external window: Window\nlet local: Window = window\nlocal.every()', "Window", member="every"))

	def test_callable_members_can_use_the_documented_inline_receiver(self):
		hints = {"console": "ConsoleFacade", "ConsoleFacade.info": "ConsoleLevelPort"}
		self.assertTrue(declares_instance('console.info("task.done")', "ConsoleLevelPort", hints, "operator"))

	def test_member_inherits_class_example_with_inferred_factory_result(self):
		owner = DOCUMENT.replace(":api increment", ":api Window")
		owner = owner.replace("console.stdout.writeLine(increment(2))", "let setupWindow = openWindow()")
		owner = owner[:owner.index("export fn")]
		factory = DOCUMENT.replace(":api increment", ":api openWindow")
		factory = factory.replace("export fn increment(value: Number): Number => value + 1", "export fn openWindow() => createWindow()")
		member = DOCUMENT.replace(":api increment", ":api Window.every")
		member = member.replace("console.stdout.writeLine(increment(2))", "setupWindow.every()")
		member = member.replace("export fn increment(value: Number): Number => value + 1", "fn every() {}")
		indented = "".join("\t" + line for line in member.splitlines(keepends=True))
		self.write_document("math.el", owner + "export class Window {\n" + indented + "}\n"
			+ factory + "fn createWindow() { return Window() }\n")
		model = collect(self.root)
		entry = next(entry for entry in model["entries"] if entry["name"] == "openWindow")
		self.assertEqual(entry["return_type"], "Window")

	def test_example_uses_local_export_return_and_specialized_constructor(self):
		owner = DOCUMENT.replace(":api increment", ":api Window")
		owner = owner[:owner.index("export fn")].replace("console.stdout.writeLine(increment(2))", "let setupWindow = showWindow()")
		member = DOCUMENT.replace(":api increment", ":api Window.every")
		member = member.replace("console.stdout.writeLine(increment(2))", "setupWindow.every()")
		member = member.replace("export fn increment(value: Number): Number => value + 1", "fn every() {}")
		indented = "".join("\t" + line for line in member.splitlines(keepends=True))
		self.write_document("math.el", owner + "export class Window {\n" + indented
			+ "}\nexport fn showWindow(): Window { return Window() }\n")
		self.assertEqual(collect(self.root)["coverage"]["documented_apis"], 2)
		self.assertTrue(declares_instance('let Dense = Tensor<element: Number>\nlet matrix = Dense(@[2, 2], @[1, 2, 3, 4])', "Tensor"))

	def test_example_infers_receiver_through_annotated_member_chain(self):
		owner = DOCUMENT.replace(":api increment", ":api Window")
		owner = owner[:owner.index("export fn")].replace("console.stdout.writeLine(increment(2))",
			"// @external factory: Builder\n/// \t\tlet window = factory.prepare().open()")
		member = DOCUMENT.replace(":api increment", ":api Window.every")
		member = member.replace("console.stdout.writeLine(increment(2))", "window.every()")
		member = member.replace("export fn increment(value: Number): Number => value + 1", "fn every() {}")
		indented = "".join("\t" + line for line in member.splitlines(keepends=True))
		self.write_document("math.el", owner + "export class Window {\n" + indented
			+ "}\nclass Builder { fn prepare(): Prepared {} }\nclass Prepared { fn open(): Window {} }\n")
		self.assertEqual(collect(self.root)["coverage"]["documented_apis"], 2)
		self.write_document("math.el", owner.replace("// @external factory: Builder", "let factory = Builder()")
			+ "export class Window {\n" + indented
			+ "}\nclass Builder { fn prepare(): Prepared {} }\nclass Prepared { fn open(): Window {} }\n")
		self.assertEqual(collect(self.root)["coverage"]["documented_apis"], 2)

	def test_local_factory_inference_does_not_treat_the_function_itself_as_an_instance(self):
		setup = "fn makeWindow() => Window()\n"
		self.assertTrue(declares_instance(setup + "makeWindow().every()", "Window", member="every"))
		self.assertFalse(declares_instance(setup + "let callback = makeWindow\ncallback.every()", "Window", member="every"))

	def test_documented_alias_links_to_public_declaration(self):
		self.write_document("bridge.el", DOCUMENT.split("export fn")[0].replace(":api increment", ":api addOne")
			+ 'export increment as addOne from "file:./math.el"\n')
		(self.stdlib / "index.el").write_text('export addOne from "file:./bridge.el"\n')
		model = collect(self.root)
		self.assertEqual(model["exports"]["bridge"]["addOne"]["id"], "bridge::addOne")
		self.assertEqual(model["environment"][0]["id"], "bridge::addOne")
		self.assertEqual(model["environment"][0]["source"], "bridge.el")

	def test_environment_alias_cycles_and_source_link(self):
		(self.stdlib / "index.el").write_text('export increment as count from "file:./bridge.el"\nexport { mystery } from "file:./missing.el"\nexport { cycle } from "file:./cycle.el"\n')
		(self.stdlib / "bridge.el").write_text('export increment from "file:./math.el"\n')
		(self.stdlib / "cycle.el").write_text('export { cycle } from "file:./index.el"\n')
		model = collect(self.root)
		items = {item["name"]: item for item in model["environment"]}
		self.assertEqual(items["count"]["id"], "math::increment")
		self.assertEqual(items["count"]["signature"], "export fn increment(value: Number): Number")
		self.assertIsNone(items["mystery"]["id"])
		self.assertIsNone(items["cycle"]["source"])
		page = render(model)["environment.md"]
		self.assertIn("[math.el:10](modules/math.md#api-", page)
		self.assertIn("`count`", page)
		html = markdown.markdown(page, extensions=["tables"])
		self.assertIn("</table>\n<h2>M</h2>", html)

	def test_long_environment_table_keeps_every_symbol_in_order(self):
		model = collect(self.root)
		names = [f"alpha{i:04}" for i in range(1000)]
		model["environment"] = [dict(name=name, id=None, source=None, signature=None) for name in names]
		page = render(model)["environment.md"]
		html = markdown.markdown(page, extensions=["tables"])
		self.assertGreater(html.count("<table>"), 1)
		self.assertEqual(html.count("<table>"), html.count("<h3>") + 1)
		self.assertEqual([line.split("</span><code>")[1].split("</code>")[0]
			for line in html.splitlines() if "</span><code>" in line], names)

	def test_environment_follows_declarations_with_qualified_attributes(self):
		(self.stdlib / "index.el").write_text('export { Truth } from "file:./truth.el"\n')
		(self.stdlib / "truth.el").write_text('export @builtin:jahu:xata class Truth {}\n')
		item, = collect(self.root)["environment"]
		self.assertEqual(item["name"], "Truth")
		self.assertEqual(item["source"], "truth.el")
		self.assertIn("class Truth", item["signature"])

	def test_environment_sorts_casefold_ties_by_exact_name(self):
		(self.stdlib / "index.el").write_text(
			"export const beta = 1\nexport const Beta = 2\nexport const alpha = 3\nexport const Alpha = 4\n")
		self.assertEqual([item["name"] for item in collect(self.root)["environment"]],
			["Alpha", "alpha", "Beta", "beta"])

	def test_environment_keeps_same_module_overload_families(self):
		(self.stdlib / "index.el").write_text('export { increment, Widget } from "file:./math.el"\n')
		self.write_document("math.el", DOCUMENT + '\nexport fn increment(value: Text): Text => value\nexport class Widget {}\nexport fn Widget(): type {}\n')
		items = {item["name"]: item for item in collect(self.root)["environment"]}
		self.assertEqual(items["increment"]["id"], "math::increment")
		self.assertEqual(items["Widget"]["source"], "math.el")
		self.assertIn("export class Widget", items["Widget"]["signature"])
		self.assertIn("export fn Widget", items["Widget"]["signature"])

	def test_environment_links_all_function_sources_once(self):
		(self.stdlib / "index.el").write_text('export increment from "file:./math.el"\nexport increment from "file:./typed.el"\nexport increment from "file:./bridge.el"\n')
		(self.stdlib / "bridge.el").write_text('export increment from "file:./math.el"\n')
		(self.stdlib / "typed.el").write_text('export fn increment(n: Integer): Integer => n+1\nexport fn increment(n: Ratio): Ratio => n+1\n')
		model = collect(self.root)
		item, = model["environment"]
		self.assertIsNone(item["id"])
		self.assertIsNone(model["exports"]["index"]["increment"]["id"])
		self.assertEqual([group["source"] for group in item["function_sources"]], ["math.el", "typed.el"])
		page = render(model)["environment.md"]
		self.assertEqual(page.count("(modules/math.md#api-"), 1)
		self.assertIn("typed.el#L1", page)
		self.assertIn("increment(n: Integer)", page)
		self.assertIn("increment(n: Ratio)", page)

	def test_environment_conservative_sources_and_anchors(self):
		(self.stdlib / "index.el").write_text('export { thing } from "file:./plain.el"\nexport { absent } from "file:./conditional.el"\nexport { outside } from "file:../../outside.el"\nlet fake = \'export { invented } from "file:./plain.el"\'\n// export { madeup } from "file:./plain.el"\n')
		(self.stdlib / "plain.el").write_text('export const thing = Widget()\n')
		(self.stdlib / "conditional.el").write_text('#if FLAG\nexport const absent = Widget()\n#endif\n')
		(self.root / "outside.el").write_text('export const outside = Widget()\n')
		model = collect(self.root)
		items = {item["name"]: item for item in model["environment"]}
		self.assertEqual(items["thing"]["value_type"], "Widget")
		self.assertIsNone(items["thing"]["id"])
		self.assertIsNone(items["absent"]["source"])
		self.assertIsNone(items["outside"]["source"])
		self.assertNotIn("invented", items)
		self.assertNotIn("madeup", items)
		from stdlib_docs import anchor
		page = render(model)["environment.md"]
		self.assertIn(f'<span id="{anchor("thing")}"></span>', page)
		self.assertIn('`export const thing`', page)
		self.assertIn('## T', page)

	def test_declarations_and_exports_use_the_same_source_read(self):
		path = self.stdlib / "math.el"
		read_bytes = Path.read_bytes
		def read_then_change(file):
			data = read_bytes(file)
			if file == path:
				file.write_text("export class Different {}")
			return data
		with patch.object(Path, "read_bytes", read_then_change):
			model = collect(self.root)
		self.assertEqual(model["exports"]["math"]["increment"]["id"], "math::increment")
		self.assertNotIn("Different", {item["name"] for item in model["types"]})

	def test_single_reexport_type_is_visible_locally_and_downstream(self):
		(self.stdlib / "types.el").write_text("export class Original {}")
		doc = DOCUMENT.replace("): Number =>", "): Alias =>")
		self.write_document("math.el", 'export Original as Alias from "el:types.el"\n' + doc)
		model = collect(self.root)
		entry = next(e for e in model["entries"] if e["id"] == "math::increment")
		self.assertEqual(entry["type_references"]["return_type"][0]["target"]["name"], "Original")
		self.assertEqual(model["exports"]["math"]["Alias"]["source"], "types.el")
		self.assertNotIn("Original", model["exports"]["math"])

	def test_public_module_exports_resolve_alias_identity(self):
		(self.stdlib / "public").mkdir()
		(self.stdlib / "public/index.el").write_text('export increment as count from "file:../math.el"\nexport { unknown } from "file:../missing.el"\n')
		model = collect(self.root)
		self.assertEqual(model["exports"]["public/index"]["count"]["id"], "math::increment")
		self.assertEqual(model["exports"]["math"]["increment"]["id"], "math::increment")
		self.assertNotIn("increment", model["exports"]["public/index"])
		self.assertIsNone(model["exports"]["public/index"]["unknown"]["id"])

	def test_directory_reexports_keep_documented_and_undocumented_names(self):
		(self.stdlib / "public").mkdir()
		(self.stdlib / "public/index.el").write_text('export /.*/ from "file:../math.el"\n', encoding="utf-8")
		self.write_document("math.el", DOCUMENT + "\nexport lazy let answer = 72")
		bindings = collect(self.root)["exports"]["public/index"]
		self.assertEqual(bindings["increment"]["id"], "math::increment")
		self.assertEqual(bindings["answer"]["source"], "math.el")
		self.assertIsNone(bindings["answer"]["id"])

	def test_explicit_names_are_indexed_without_choosing_a_platform(self):
		(self.stdlib / "platform.el").write_text('#if FLAG\nexport const location = 1\n#endif\nexport extern {\n  "odd$label"(value: ptr): ptr as nativeLabel,\n  @foreignControlSafe regular(): ptr\n} from "library"\n', encoding="utf-8")
		bindings = collect(self.root)["exports"]["platform"]
		self.assertEqual(set(bindings), {"location", "nativeLabel", "regular"})
		self.assertTrue(all(binding["id"] is None for binding in bindings.values()))

	def test_overload_family_anchor_and_member_overview(self):
		one = DOCUMENT.replace(":api increment", ":api Widget.increment~one")
		two = DOCUMENT.replace(":api increment", ":api Widget.increment~two")
		self.write_document("math.el", one + two)
		model = collect(self.root)
		page = render(model)["modules/math.md"]
		from stdlib_docs import anchor
		self.assertIn(f'<span id="{anchor("math::Widget.increment")}"></span>', page)
		self.assertIn("## 成员总览", page)
		self.assertEqual(page.count(f'<span id="{anchor("math::Widget.increment")}"></span>'), 1)

	def test_render_initializer_and_link_unique_types(self):
		doc = DOCUMENT.replace(":api increment", ":api Widget").replace("export fn increment(value: Number): Number => value + 1", "export class Widget {}")
		value = DOCUMENT.replace(":api increment", ":api thing").replace("export fn increment(value: Number): Number => value + 1", "export const thing = Widget()")
		member = DOCUMENT.replace(":api increment", ":api Widget.child").replace("export fn increment(value: Number): Number => value + 1", "get child(): Widget { return this }")
		member = member.replace("console.stdout.writeLine(increment(2))", "let widget = Widget()\n/// \t\twidget.child")
		self.write_document("math.el", doc + value + member, encoding="utf-8")
		model = collect(self.root)
		page = render(model)["modules/math.md"]
		self.assertIn("export const thing = Widget()", page)
		self.assertIn("**类型**：[`Widget`](math.md#api-", page)
		self.assertIn("**返回类型**：[`Widget`](math.md#api-", page)
		self.write_document("other.el", doc)
		page = render(collect(self.root))["modules/math.md"]
		self.assertIn("**类型**：[`Widget`](math.md#api-", page)

	def test_contextual_type_definitions_and_compound_links(self):
		(self.stdlib / "public").mkdir()
		(self.stdlib / "public/index.el").write_text('export { Original as Alias } from "file:../types.el"\n')
		(self.stdlib / "types.el").write_text('export class Original {}\nexport let Bool: type = t_t | f_t\nexport fn Bool(value): Bool { return value }\nexport @builtin:jahu:xata class t_t {}\nexport @builtin:jahu:netra class f_t {}\n')
		(self.stdlib / "other.el").write_text('export class Original {}\n')
		doc = DOCUMENT.replace("export fn increment(value: Number): Number => value + 1", "export fn increment(value: ptr): Alias<element: Bool>[] | type | any | ptr { return value }")
		self.write_document("math.el", 'import { Alias } from "file:./public/index.el"\nimport { Bool } from "file:./types.el"\n' + doc)
		model = collect(self.root)
		entry = next(e for e in model["entries"] if e["id"] == "math::increment")
		refs = {x["name"]: x["target"] for x in entry["type_references"]["return_type"]}
		self.assertEqual(refs["Alias"]["source"], "types.el")
		self.assertEqual(refs["Alias"]["name"], "Original")
		self.assertEqual(refs["Bool"]["source"], "types.el")
		self.assertEqual(refs["type"]["type"], "builtin")
		self.assertEqual(refs["any"]["type"], "builtin")
		self.assertEqual(refs["ptr"]["type"], "builtin")
		bool_def = next(x for x in model["types"] if x["name"] == "Bool" and x["signature"].startswith("let"))
		self.assertEqual(bool_def["initializer"], "t_t | f_t")
		self.assertTrue(any(x["name"] == "t_t" for x in model["types"]))
		page = render(model)["modules/math.md"]
		self.assertIn("[`Alias`](../types.md#api-", page)
		self.assertIn("[`Bool`](../types.md#api-", page)
		self.assertIn("reference/language/foreign.md", page)
		self.assertIn("let Bool: type = t_t | f_t", render(model)["types.md"])

	def test_lexical_factory_and_value_parameters_and_local_alias(self):
		doc = DOCUMENT.replace(":api increment", ":api Box.item").replace("export fn increment(value: Number): Number => value + 1", "fn item(start: Number, end: Number): Entry<element: element, size: end - start> { return value }")
		doc = doc.replace("console.stdout.writeLine(increment(2))", "let box = Box<element: type>()\n/// \t\tbox.item(0, 1)")
		self.write_document("math.el", 'export fn Box(element: type): type {\n let Entry: type = element\n class BoxValue {\n' + doc + '}\n}\n')
		model = collect(self.root)
		entry = next(e for e in model["entries"] if e["name"] == "Box.item")
		refs = {ref["name"]: ref["target"] for ref in entry["type_references"]["return_type"]}
		self.assertEqual(refs["element"]["parameter_kind"], "type")
		self.assertEqual(refs["start"]["parameter_kind"], "value")
		self.assertEqual(refs["end"]["parameter_kind"], "value")
		self.assertEqual(refs["Entry"]["type"], "definition")
		page = render(model)["types.md"]
		for target in refs.values(): self.assertIn(target["fragment"], page)

	def test_multiline_export_attributes_resolve_imported_type(self):
		(self.stdlib / "types.el").write_text('export @assign(mode: "copy")\n@defaults(options: @{})\nclass Reader {}\n')
		doc = DOCUMENT.replace("export fn increment(value: Number): Number => value + 1", "export fn increment(): Reader { return value }")
		self.write_document("math.el", 'import { Reader } from "file:./types.el"\n' + doc)
		entry = next(e for e in collect(self.root)["entries"] if e["name"] == "increment")
		self.assertEqual(entry["type_references"]["return_type"][0]["target"]["source"], "types.el")

	def test_conditional_export_links_selection_without_picking_branch(self):
		selection = 'if (target()) {\n export { Word as W } from "file:./fast.el"\n} else {\n export { Other as W } from "file:./slow.el"\n}\n'
		(self.stdlib / "choice.el").write_text(selection)
		(self.stdlib / "fast.el").write_text("export class Word {}\n")
		(self.stdlib / "slow.el").write_text("export class Other {}\n")
		doc = DOCUMENT.replace("export fn increment(value: Number): Number => value + 1", "export fn increment(): Alias { return value }")
		self.write_document("math.el", 'import { W as Alias } from "file:./choice.el"\n' + doc)
		model = collect(self.root)
		entry = next(e for e in model["entries"] if e["name"] == "increment")
		target = entry["type_references"]["return_type"][0]["target"]
		self.assertEqual(target["type"], "conditional")
		self.assertEqual(target["source"], "choice.el")
		self.assertIsNone(target["id"])
		definition = next(x for x in model["types"] if x.get("conditional"))
		self.assertEqual(definition["signature"], selection.strip())
		page = render(model)["types.md"]
		self.assertIn(target["fragment"], page)
		self.assertIn('file:./fast.el', page)
		self.assertIn('file:./slow.el', page)
		(self.stdlib / "choice.el").write_text(selection.replace('export { Other as W }', 'export { Other as Missing }'))
		entry = next(e for e in collect(self.root)["entries"] if e["name"] == "increment")
		self.assertIsNone(entry["type_references"]["return_type"][0]["target"])

	def test_determinism_check_and_stale_cleanup(self):
		pages = render(collect(self.root))
		write_pages(self.output, pages)
		mtime = (self.output / "api.json").stat().st_mtime_ns
		write_pages(self.output, render(collect(self.root)))
		self.assertEqual((self.output / "api.json").stat().st_mtime_ns, mtime)
		write_pages(self.output, pages, check=True)
		(self.output / "handwritten.md").write_text("keep")
		with self.assertRaisesRegex(DocumentationError, "stale"):
			write_pages(self.output, {}, check=True)
		write_pages(self.output, {})
		self.assertFalse((self.output / "api.json").exists())
		self.assertTrue((self.output / "handwritten.md").exists())

	def test_protect_edited_generated_file(self):
		pages = render(collect(self.root))
		write_pages(self.output, pages)
		(self.output / "index.md").write_text("hand edit")
		with self.assertRaisesRegex(DocumentationError, "was edited"):
			write_pages(self.output, pages)

	def test_protect_unowned_file(self):
		self.output.mkdir()
		(self.output / "index.md").write_text("handwritten")
		with self.assertRaisesRegex(DocumentationError, "unowned"):
			write_pages(self.output, render(collect(self.root)))

	def test_manifest_cannot_escape_output(self):
		self.output.mkdir()
		(self.output / ".generated.json").write_text(json.dumps({"../outside": "abc"}))
		with self.assertRaisesRegex(DocumentationError, "unsafe"):
			write_pages(self.output, {})

	def test_duplicates_and_unresolved_references(self):
		self.write_document("math.el", DOCUMENT + DOCUMENT)
		with self.assertRaisesRegex(DocumentationError, "duplicate"):
			collect(self.root)
		self.write_document("math.el", DOCUMENT.replace("/// :param", "/// :see missing::symbol\n/// :param"))
		with self.assertRaisesRegex(DocumentationError, "unknown :see"):
			collect(self.root)

	def test_cross_module_reference_and_overload(self):
		(self.stdlib / "nested").mkdir()
		self.write_document("nested/other.el", DOCUMENT.replace(":api increment", ":api increment~number").replace("/// :param", "/// :see math::increment\n/// :param"))
		model = collect(self.root)
		self.assertEqual(model["coverage"]["documented_apis"], 2)
		page = render(model)["modules/nested/other.md"]
		self.assertIn("../math.md#api-", page)

	def test_github_source_links(self):
		model = collect(self.root)
		page = render(model)["modules/math.md"]
		self.assertIn("[在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/math.el#L10)", page)
		page = render(model, "https://github.com/example/el/blob/review/src/stdlib/")["modules/math.md"]
		self.assertIn("https://github.com/example/el/blob/review/src/stdlib/math.el", page)

	def test_reference_leads_with_description_and_folds_long_attributes(self):
		attribute = '@policy(data: @{\n' + '\n'.join(f'\tfield{i}: {i},' for i in range(8)) + '\n})\n'
		self.write_document("math.el", DOCUMENT.replace("export fn", attribute + '@bounded(time: O(1))\nexport fn'))
		page = render(collect(self.root))["modules/math.md"]
		self.assertLess(page.index("Add one."), page.index("```el"))
		visible = page[page.index("```el"):page.index("??? note")]
		self.assertIn('@bounded(time: O(1))', visible)
		self.assertNotIn("field7", visible)
		self.assertIn("\t@policy(data:", page)

	def test_reference_indexes_link_to_exact_symbol_and_group(self):
		(self.stdlib / "nested").mkdir()
		self.write_document("nested/other.el", DOCUMENT.replace(":api increment", ":api increment~number"))
		pages = render(collect(self.root))
		self.assertIn("[root](categories/root.md)", pages["index.md"])
		self.assertIn("[nested](categories/nested.md)", pages["index.md"])
		self.assertIn("[math.el](modules/math.md)", pages["modules.md"])
		self.assertIn("[increment~number](../modules/nested/other.md#api-", pages["categories/nested.md"])
		self.assertIn("[increment~number](modules/nested/other.md#api-", pages["symbols.md"])
		self.assertLess(pages["symbols.md"].index("[increment]"), pages["symbols.md"].index("[increment~number]"))


if __name__ == "__main__":
	unittest.main()
