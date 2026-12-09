---
title: 友加畅捷管理系统 /Controllers/ajax/downloadfile.ashx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ywKfK84HZXL7ALJu-ZafdpDQGyQWCM4v9MbzsMDIZM8dzxYYgML0On4ah8vorHcLwc_IAQiVcw5dX2I9-lSZG2UN7Ewrg7CVQ9F2AbCvSA9BcGPkl2G5bJB3SqTe8aoxk3PzuhhbDYBAqQ
references:
- https://mrxn.net/jswz/youjiasoft-downloadfile-file-read.html
- https://www.ddpoc.com/DVB-2025-10323.html
- https://www.wlaqsys.com/archives/12847
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-fileread.html
- https://www.gm7.org/archives/19722
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
---

# 友加畅捷管理系统 /Controllers/ajax/downloadfile.ashx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ywKfK84HZXL7ALJu-ZafdpDQGyQWCM4v9MbzsMDIZM8dzxYYgML0On4ah8vorHcLwc_IAQiVcw5dX2I9-lSZG2UN7Ewrg7CVQ9F2AbCvSA9BcGPkl2G5bJB3SqTe8aoxk3PzuhhbDYBAqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

友加畅捷是一款面向预算有限、对信息化需求快速、功能覆盖完整的中小企业的进销存软件。友加畅捷 downloadfile.ashx 接口存在任意文件下载漏洞。未经授权的远程攻击者可以利用该漏洞，造成敏感信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-downloadfile-file-read.html
- https://www.ddpoc.com/DVB-2025-10323.html
- https://www.wlaqsys.com/archives/12847
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-fileread.html
- https://www.gm7.org/archives/19722
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
