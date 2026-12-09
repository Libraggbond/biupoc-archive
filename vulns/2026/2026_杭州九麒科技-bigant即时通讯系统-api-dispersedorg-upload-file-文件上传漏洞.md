---
title: 杭州九麒科技-BigAnt即时通讯系统 /api/dispersedOrg/upload_file 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 杭州九麒科技BigAnt即时通讯系统
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HaSNHOHUxeT4olf2K7YJAx3lyK4GvqRUqtmFy9sS4nEXEF5t7sW_GkzV_ZpRbOKA0aj3uNn5UD87t-zucGJzjvTeOCqvJJADGt-YiUPIadvWIT56V20xnW-RCVoEnll5oxvNY8FdkvPQ-LEcxDVn_B4qnS3BiwI
references:
- https://mrxn.net/jswz/bigant-dispersedOrg-upload_file-rce.html
- https://www.bigant.cn/article/news.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-00219
- https://www.gsdzj.gov.cn/info/1033/12199.htm
- http://www.linuxidc.com/Linux/2013-01/77640.htm
- https://cn-sec.com/archives/3922830.html
- https://x.threatbook.com/v5/vul/notice
---

# 杭州九麒科技-BigAnt即时通讯系统 /api/dispersedOrg/upload_file 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HaSNHOHUxeT4olf2K7YJAx3lyK4GvqRUqtmFy9sS4nEXEF5t7sW_GkzV_ZpRbOKA0aj3uNn5UD87t-zucGJzjvTeOCqvJJADGt-YiUPIadvWIT56V20xnW-RCVoEnll5oxvNY8FdkvPQ-LEcxDVn_B4qnS3BiwI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：杭州九麒科技BigAnt即时通讯系统
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

杭州九麒科技 BigAnt 即时通讯系统的 /api/dispersedOrg/upload_file 接口存在文件上传漏洞。攻击者可通过构造恶意请求，指定外部 URL（如 http://127.0.0.1:8001/data.txt）作为文件上传目标，触发系统下载并保存外部文件。该漏洞允许攻击者上传恶意文件，可能导致远程代码执行或敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/bigant-dispersedOrg-upload_file-rce.html
- https://www.bigant.cn/article/news.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-00219
- https://www.gsdzj.gov.cn/info/1033/12199.htm
- http://www.linuxidc.com/Linux/2013-01/77640.htm
- https://cn-sec.com/archives/3922830.html
- https://x.threatbook.com/v5/vul/notice
