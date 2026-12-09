---
title: 孚盟云CRM /m/Dingding/Ajax/AjaxReadMail.ashx downLoadAttachFiles 目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EF3tmwajVSjeBg0DBBiP6a8LoHhNAsGZvejCWdQ5zl06ihTJt13jN2Z5NuEwr6e1FQGpoK5z24AXxdz5FQLPx7DJ2oeyRGWZzus5Ur6oBE6rEb9HEU-zhXCLSSaLJ0i-uulFlMZdGWn6tFvx
references:
- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxReadMail-sqli.html
- https://disk.scan.cm/All_wiki/--Vulnerability-main/%E5%AD%9A%E7%9B%9F%E4%BA%91%20CRM%E7%B3%BB%E7%BB%9F%E5%A4%9A%E4%B8%AA%E9%AB%98%E5%8D%B1%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/61c3ac6c-bba4-4631-9b84-9829e9ae80f2
- https://xz.aliyun.com/t/9438
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://stack.chaitin.com/vuldb/detail/5d597ea5-4955-4559-ad7d-6849aac9d112
---

# 孚盟云CRM /m/Dingding/Ajax/AjaxReadMail.ashx downLoadAttachFiles 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EF3tmwajVSjeBg0DBBiP6a8LoHhNAsGZvejCWdQ5zl06ihTJt13jN2Z5NuEwr6e1FQGpoK5z24AXxdz5FQLPx7DJ2oeyRGWZzus5Ur6oBE6rEb9HEU-zhXCLSSaLJ0i-uulFlMZdGWn6tFvx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：孚盟云CRM
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

孚盟云 CRM 的 /m/Dingding/Ajax/AjaxReadMail.ashx 接口存在目录遍历漏洞。攻击者通过构造恶意请求，利用 filePath 参数传递包含 ../../ 等路径遍历字符的文件路径，能够访问并下载服务器上任意文件。例如，攻击者可以访问并下载敏感文件（如系统配置文件 hosts）等，导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxReadMail-sqli.html
- https://disk.scan.cm/All_wiki/--Vulnerability-main/%E5%AD%9A%E7%9B%9F%E4%BA%91%20CRM%E7%B3%BB%E7%BB%9F%E5%A4%9A%E4%B8%AA%E9%AB%98%E5%8D%B1%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/61c3ac6c-bba4-4631-9b84-9829e9ae80f2
- https://xz.aliyun.com/t/9438
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://stack.chaitin.com/vuldb/detail/5d597ea5-4955-4559-ad7d-6849aac9d112
