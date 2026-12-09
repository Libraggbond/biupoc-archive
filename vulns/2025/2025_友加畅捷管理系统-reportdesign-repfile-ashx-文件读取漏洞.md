---
title: 友加畅捷管理系统 /ReportDesign/RepFile.ashx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aWfqaSiBGls7SmIJD-3JFGV7ZMFAu5r7B3DuHIQlGodoBhWyDJSscKEf9EmjmwuXdjDhTTwnNzIEUD2FgpNDWxeOd9-o5isNvXmXyezVDeFTzHZsm5_Uis749T4aSdxxkQ
references:
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-fileread.html
- https://cn-sec.com/archives/4673779.html
- https://www.gm7.org/archives/18690
- https://www.gm7.org/archives/19722
- https://security.zone.ci/secarticles/wx/476134.html
- https://cn-sec.com/archives/4791342.html
- https://www.ddpoc.com/DVB-2025-10324.html
- https://zone.ci/secarticles/wx/475823.html
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-upload-rce.html
---

# 友加畅捷管理系统 /ReportDesign/RepFile.ashx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aWfqaSiBGls7SmIJD-3JFGV7ZMFAu5r7B3DuHIQlGodoBhWyDJSscKEf9EmjmwuXdjDhTTwnNzIEUD2FgpNDWxeOd9-o5isNvXmXyezVDeFTzHZsm5_Uis749T4aSdxxkQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

友加畅捷管理系统的 /ReportDesign/RepFile.ashx接口存在文件读取漏洞，攻击者可通过构造恶意请求（如 RepFile=../web.config）读取服务器上的任意文件，包括敏感配置文件（如 web.config）、数据库连接信息、源代码等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-fileread.html
- https://cn-sec.com/archives/4673779.html
- https://www.gm7.org/archives/18690
- https://www.gm7.org/archives/19722
- https://security.zone.ci/secarticles/wx/476134.html
- https://cn-sec.com/archives/4791342.html
- https://www.ddpoc.com/DVB-2025-10324.html
- https://zone.ci/secarticles/wx/475823.html
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-upload-rce.html
