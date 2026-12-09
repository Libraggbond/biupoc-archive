---
title: LibYAML Scanner yaml_parser_scan_uri_escapes堆溢出漏洞
cve: ''
severity: 中危
type: Overflow
vendor: ''
product: LibYAML
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Mc7AIRNoVHdXuPYtXc9u57QO_OHD3AWR5B1ykoQ3J3lfaKgd5nOzYzLkuT_bq1ktR6QQ59Xk1t7_u3ah5koj5afmc71fiWcBsc7WmL_K1bZ3Vg
references: []
---

# LibYAML Scanner yaml_parser_scan_uri_escapes堆溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mc7AIRNoVHdXuPYtXc9u57QO_OHD3AWR5B1ykoQ3J3lfaKgd5nOzYzLkuT_bq1ktR6QQ59Xk1t7_u3ah5koj5afmc71fiWcBsc7WmL_K1bZ3Vg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Overflow
- **影响产品**：LibYAML
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

LibYAML实现读写功能的组件LibYAML scanner中存在堆溢出漏洞。该漏洞是由于对YAML文档URI中的百分制编码内容验证不当造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
