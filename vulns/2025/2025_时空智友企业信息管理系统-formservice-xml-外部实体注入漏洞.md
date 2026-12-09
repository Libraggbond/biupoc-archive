---
title: 时空智友企业信息管理系统 /formservice XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,HW-2025
vendor: 时空智友
product: 时空智友企业信息管理系统
published: '2025-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7MAucC9O20ERFbjDKSIFwUIywCNanug3swr2xnIJGR8jNHBgH7EkDmTTvB-_H1gjdae6WgQUOoqkX4rJtY3ZCbwYYYWgtqZxBLdwlCJlSl9EqdVqV4JLZaKuchSqkdwUjpEEWIYuFfrA
references:
- https://mrxn.net/jswz/yonyou-updater-startUpdateStudio-xxe.html
- https://cn-sec.com/archives/4879673.html
- https://cn-sec.com/archives/tag/formservice
- https://mrxn.net/jswz/yonyou-updater-getStudioFile-fileread.html
- https://cn-sec.com/archives/2158662.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%91%E6%97%B6%E7%A9%BA/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9Fformservice%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2316072.html
- https://zhuanlan.zhihu.com/p/657691422
---

# 时空智友企业信息管理系统 /formservice XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7MAucC9O20ERFbjDKSIFwUIywCNanug3swr2xnIJGR8jNHBgH7EkDmTTvB-_H1gjdae6WgQUOoqkX4rJtY3ZCbwYYYWgtqZxBLdwlCJlSl9EqdVqV4JLZaKuchSqkdwUjpEEWIYuFfrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,HW-2025
- **影响产品**：时空智友企业信息管理系统
- **收录日期**：2025-07-25
- **PoC 状态**：Not yet public

## 描述

时空智友企业信息管理系统是一款企业信息管理软件，旨在帮助企业实现流程化管控和互联网化构建。系统的 /formservice 接口存在 XML 外部实体注入（XXE）漏洞，攻击者可以通过构造恶意的 XML 请求利用该漏洞，可能导致敏感信息泄露或进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-updater-startUpdateStudio-xxe.html
- https://cn-sec.com/archives/4879673.html
- https://cn-sec.com/archives/tag/formservice
- https://mrxn.net/jswz/yonyou-updater-getStudioFile-fileread.html
- https://cn-sec.com/archives/2158662.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%91%E6%97%B6%E7%A9%BA/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9Fformservice%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2316072.html
- https://zhuanlan.zhihu.com/p/657691422
