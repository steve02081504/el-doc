# el-doc 协作约定

- 文档写作遵守 [AUTHORING.md](AUTHORING.md)。
- “补充”“完善”“校对”文档不授权修改现有 slogan、首页介绍、项目定位或宣传文案；这些内容只有用户明确要求修改时才能改，不以润色、事实核对或补充实现状态为由自行重写。
- 发现上述文案与规范或实现存在差异时，只向用户说明证据与建议；技术细节和实现边界写在对应参考页，不擅自调整项目的对外介绍。
- 跨仓检查见[文档工具](../el-maintenance-tools/docs/README.md)。在本仓库运行 `python ../el-maintenance-tools/tool.py generate_el_doc_symbol_routes docs --output ../el/examples/wiki/el-doc-symbol-routes.tsv --check` 核对 Wiki 路由。生成站点和缓存由文档构建管理，保留版本控制中的输入。
