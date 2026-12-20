# EL 语言参考

EL 的语言、标准库和工具链参考站，附入门教程与实战指南。使用 Zensical 构建，通过 GitHub Pages 发布。

- 在线阅读：[EL 语言参考](https://steve02081504.github.io/el-doc/)
- 本地预览与构建：见[本地构建](#本地构建)。
- 写作约定：[AUTHORING.md](AUTHORING.md)。

## 本地构建

使用宿主 Python，不创建或激活虚拟环境。CI 使用 Python 3.12；下列命令在仓库根目录运行。Windows 如果习惯使用 `py -3.12`，或 Unix 上只有 `python3`，将以下所有 `python` 换成同一个解释器命令。

```text
python -m pip install -r requirements.txt
python scripts/build_site.py serve
```

若系统将 Python 标为由发行版管理，请通过发行版的包管理器安装 `requirements.txt` 所需依赖；若发行版不提供所需版本，使用另一套由自己管理的宿主 Python。不要强制 pip 覆盖系统 Python 的限制。

修改后重启预览以重新构建；只做构建检查时运行 `python scripts/build_site.py build`。

## 结构

| 入口 | 内容与维护位置 |
| --- | --- |
| 参考首页 | `docs/index.md`，按主题直达语言与库参考 |
| 语言参考 | `docs/reference/language/`，语法、语义、限制与规范出处 |
| 标准库参考 | `docs/stdlib/api/`，从源码注释生成的分类、模块、符号索引及 API 页 |
| 工具链参考 | `docs/toolchain.md` 与实现边界说明 |
| 教程与指南 | `docs/tutorials/index.md`；原有 `beginner/`、`language/`、`stdlib/` 和 `practice/` 页面保留 URL |

参考页按查询主题组织，不要求按章节顺序阅读。入门和实战按导航生成阅读路线。语言与标准库各自收录指南和参考。

## 从源码生成标准库参考

运行对应平台的脚本，默认使用与本仓库同级的 `el` 检出：

```text
update_stdlib.bat
sh update_stdlib.sh
```

生成需要一些时间。Windows 批处理无参数运行时会在结束后暂停，方便查看结果。脚本接受提取器的参数，例如 `--el-root /path/to/el` 指定其他检出，或 `--check` 检查快照是否过期。也可以直接运行提取器：

```text
python scripts/stdlib_docs.py --el-root /path/to/el
python scripts/stdlib_docs.py --el-root /path/to/el --check
python -m unittest discover -s tests -v
python scripts/build_site.py build
```

提取器按文件和源码顺序汇总能独立定位的注释错误。遇到词法错误时会停止分析该文件，继续检查其他文件。修复后重新运行同一命令，才能继续核对跨模块引用和快照。提取失败时保留已有快照。

提取器读取 `src/stdlib/**/*.el` 中的功能性注释，输出 Markdown 与 `api.json`。API 页、默认环境、分类页、模块索引和符号索引均从同一模型生成；`hooks/api_navigation.py` 将分类和模块自动加入导航。格式、覆盖统计与提取边界见[文档注释与生成](docs/stdlib/documentation-comments.md)。生成快照随本仓库提交，站点构建不要求另行检出 EL。

语言参考描述规范合同，API 注释描述对应源码。示例未运行验证；站点构建不证明语言能力或示例执行通过。

## 站点功能与发布

`hooks/el_lexer.py` 注册 EL 代码高亮；`hooks/random_pages.py` 与 `docs/assets/random-page.js` 优先推荐同路线文章，其余页面从人工编写的内容中选取；`docs/assets/learning.js` 提供本机阅读记录与进度组件，教程可按需使用。样式位于 `docs/stylesheets/extra.css`。

`hooks/code_links.py` 使用生成的声明模型，把 EL 代码块中的标准环境名字、可确定的导入和成员链接到参考条目，关键词链接到语言参考。构建时报告缺少导出或 API 注释的名字，并检查生成链接的页面和锚点。需要上文绑定的示例使用 `// @external` 声明名称与类型。按住 Alt 可显示代码块里的所有链接。正文和代码块中的站内文档链接都支持悬浮和键盘焦点速览。

`hooks/virtual_content.py` 在构建后拆分超过 120 项的章节目录、平面表格和列表；`docs/assets/virtual-content.js` 按阅读位置加载每批 40 项，并释放远离视口的内容。旧锚点仍可跳转，页内搜索查询完整条目索引；浏览器自带查找与打印请使用页面上的“完整页面”入口。嵌套列表保留层级，不拆分。

推送到 `master` 后，`.github/workflows/deploy.yml` 检查站点与提取器，再发布到 GitHub Pages。
