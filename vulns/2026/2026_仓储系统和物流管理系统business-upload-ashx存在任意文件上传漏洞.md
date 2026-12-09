---
title: 仓储系统和物流管理系统Business_Upload.ashx存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: 仓储系统和物流管理系统
published: '2026-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yAa76mDzHaWqOoOPtdD0GPSxBKSFiPcmGs5INff3HsyvPlVC_TVenlGAbQ5QxYb3hSvq2SHbvGRADYe-OY7UIlR74URBiUlkocTL4MKLg8gyN9Ir0-ACLSogAPBN03q4kK91eGnF3GxDlRNS
references:
- https://ddpoc.com/DVB-2026-10642.html
- https://bdziyi.com/61588/
- https://47.114.112.33/DVB-2026-10641.html
- https://www.gm7.org/archives/34916
- https://vip.bdziyi.com/author/1/page/2/?tab=post
- https://bdziyi.com/author/1/page/1107/?orderby=post__in&tab=post&status=post&type=shop_product
- https://vip.bdziyi.com/page/45/?ref=375&orderby=comment_count
---

# 仓储系统和物流管理系统Business_Upload.ashx存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yAa76mDzHaWqOoOPtdD0GPSxBKSFiPcmGs5INff3HsyvPlVC_TVenlGAbQ5QxYb3hSvq2SHbvGRADYe-OY7UIlR74URBiUlkocTL4MKLg8gyN9Ir0-ACLSogAPBN03q4kK91eGnF3GxDlRNS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：仓储系统和物流管理系统
- **收录日期**：2026-01-11
- **PoC 状态**：Not yet public

## 描述

在该仓储系统和物流管理系统中，Business_Upload.ashx接口未对上传文件进行严格的类型和权限校验，导致存在任意文件上传漏洞。攻击者可利用该漏洞上传恶意文件（如WebShell或其他后门程序），从而在服务器上实施未授权操作，对系统安全构成严重威胁。因此，建议开发人员对上传功能进行严格验证和过滤，限制文件类型和大小，同时加强权限管理和日志审计，以有效防范此类安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10642.html
- https://bdziyi.com/61588/
- https://47.114.112.33/DVB-2026-10641.html
- https://www.gm7.org/archives/34916
- https://vip.bdziyi.com/author/1/page/2/?tab=post
- https://bdziyi.com/author/1/page/1107/?orderby=post__in&tab=post&status=post&type=shop_product
- https://vip.bdziyi.com/page/45/?ref=375&orderby=comment_count
