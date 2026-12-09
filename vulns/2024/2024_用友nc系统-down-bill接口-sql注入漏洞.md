---
title: 用友NC系统 down/bill接口 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4n9eVallxUaYn5OjljhUTK1xLP4FamW6nIaTyBbbkPrqeXmOL5ZKkBSOvBxIONZnMJUJCYDWKjncQ5VCff9u14bEtFJ_yV4RKQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-bill%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7000.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3yerfile_down%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2706155.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://cn-sec.com/archives/3481674.html
- https://mrxn.net/jswz/yonyou-nc-billadd_ctr-imageupload-billType-sqli.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%98%BE%E7%A4%BA%E4%B8%8B%E8%BD%BD%E5%86%85%E5%AE%B9show_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友NC系统 down/bill接口 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4n9eVallxUaYn5OjljhUTK1xLP4FamW6nIaTyBbbkPrqeXmOL5ZKkBSOvBxIONZnMJUJCYDWKjncQ5VCff9u14bEtFJ_yV4RKQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-05-22
- **PoC 状态**：Not yet public

## 描述

用友NC可利用/portal/pt/erfile/down/bill接口中的id参数进行sql注入攻击，从而窃取服务器的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-bill%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7000.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3yerfile_down%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2706155.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://cn-sec.com/archives/3481674.html
- https://mrxn.net/jswz/yonyou-nc-billadd_ctr-imageupload-billType-sqli.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%98%BE%E7%A4%BA%E4%B8%8B%E8%BD%BD%E5%86%85%E5%AE%B9show_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
