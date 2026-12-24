# 账户数据写入与重开

数据库关闭再打开，能否用保存的盐和派生结果判断同一个口令？这个独立程序只在本机操作临时练习数据，无需启动 HTTP 服务。示例尚未编译或运行。

盐在这里的作用很具体：两个人用同一个口令，表里的派生结果也不同；拿到一份表，不能顺带算出另一份。

数据库的有序键、行记录、事务日志和备份默认使用目标机的数位基数。通过 `EngineOptions` 的 `storage` 传入 `StorageOptions(radix: …)` 可选更低的目标支持基数。重新打开、校验备份或恢复时使用当初写入的配置。

## 先在本地验证密码派生和数据库重开

在空目录保存 `account-store.el`，运行 `el run account-store.el`。下面的完整程序只使用教学口令，首次运行创建账户，再关闭数据库并重新打开验证。再次练习时另选空目录，以免重复创建同一张表。这里用 `pbkdf2_sha256`（迭代数 1000）仅作兼容外部协议的快速夹具；实际 EL 生产口令存储优先使用 `el:cryptography/` 提供的 `hashPassword` / `verifyPassword` 与进制原生 `Hash` / `Hkdf`。

```el
import { Path, make_directories } from "el:operating-system/paths/"
import { EngineOptions, openDatabase, ColumnDefinition, TableDefinition, Row } from "el:database/"
import { secure_random_bytes, pbkdf2_sha256, constant_time_equal } from "el:cryptography/"
import { encodeUtf8 } from "el:text/encoding/utf8.el"
import { hex_of, hex_bytes } from "el:text/encoding/hex.el"

let path = make_directories(Path("accounts-demo"))
let options = EngineOptions(@{node: "account-demo"})
let first = openDatabase(path, options)
try {
	let users = first.createTable(TableDefinition("users", @[
		ColumnDefinition("name", Text),
		ColumnDefinition("salt", Text),
		ColumnDefinition("iterations", Number),
		ColumnDefinition("derived", Text)
	], @["name"]))
	let salt = secure_random_bytes(16)
	let iterations = 1000
	let derived = pbkdf2_sha256(encodeUtf8("practice-only"), salt, iterations, 32)
	let receipt = users.put(@["demo", hex_of(salt), iterations, hex_of(derived)])
	if (!receipt.confirmed()) throw "注册提交没有确认"
} finally {
	first.close()
}

let reopened = openDatabase(path, options)
try {
	let users = reopened.table("users")
	let account = users.get(@["demo"])
	if (account isnot Row) throw "重开后没有找到账户"

	let salt = hex_bytes(Text(account.value(users.schema.findColumn("salt"))))
	let iterations = Number(account.value(users.schema.findColumn("iterations")))
	let expected = hex_bytes(Text(account.value(users.schema.findColumn("derived"))))
	let actual = pbkdf2_sha256(encodeUtf8("practice-only"), salt, iterations, expected.count)
	let wrong = pbkdf2_sha256(encodeUtf8("incorrect"), salt, iterations, expected.count)
	if (!constant_time_equal(actual, expected)) throw "正确口令应通过"
	if (constant_time_equal(wrong, expected)) throw "错误口令应拒绝"
	console.stdout.writeLine("重开后正确口令通过，错误口令拒绝")
} finally {
	reopened.close()
}
```

跑完上面的 `account-store.el`，看到 `重开后正确口令通过，错误口令拒绝`，就说明写入、关闭、重开和比较四步都走完了。

!!! success "检查点"
    - [ ] 终端最后一行是 `重开后正确口令通过，错误口令拒绝`
    - [ ] `account-store.el` 旁边出现 `accounts-demo` 目录


这里检查了单个账户在数据库重开后的读取。要处理并发注册和会话撤销，另见[服务设计笔记](service-design.md)。
