
# 沙井历史分线全景图 (Shajing Town Historical Panorama)

一个基于《沙井镇志》大事记开发的多维历史可视化系统。

## 功能特点 (Features)
- **7条平行历史分线**：政治行政、经济产业、军事革命、社会民生、文化教育、城乡建设、综合概况。
- **全景视角**：左对齐紧凑布局，支持在单页内纵览百年变迁。
- **深度交互**：
  - 点击节点查看详细志书原文。
  - **人物关联跳转**：支持在不同时间节点间追踪同一历史人物。
  - **全局搜索**：支持实时检索历史事件关键词。
- **玻璃拟态设计**：中心弹出框采用现代高斯模糊透明设计。

## 部署 (Deployment)
本项目为纯静态页面，可直接通过 GitHub Pages 发布。
只需将 `index.html` 部署即可。

## 数据处理 (Data Pipeline)
- `parse_events_v3.py`: 负责从 OCR 文本中提取、解析并对 500+ 事件进行多维度分类。
- `shajing_events.json`: 结构化后的历史事件数据库。
- `inject_robust.py`: 自动化数据注入工具，将解析后的 JSON 注入展示模板。

---
Produced by Antigravity AI Assistants.
