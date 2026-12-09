---
title: 智跃人力资源管理系统 /resource/servs/file/zyconfig.txt 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: 智跃人力资源管理系统
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0DkAlI9iGlNf7yBuXrS3oVtIbSkqszSlYhQ0kRYJWYwa92_Fnr5HThxDkJk09FnVlod4UmDtOaTuY4V1L0_fOoawjMAUkcKNpBqkcSksFwqh7zO7L62MNfZ33C3I7pvYWMZJPk9lFNBNi_Dhzv9dHzQ
references:
- https://cn-sec.com/archives/4679514.html
- https://www.gm7.org/archives/341
- https://stemcellsclinical.com/vulnerability?page=3
- https://wiki.shikangsi.com/list/wiki/
- https://cn-sec.com/archives/tag/%E8%87%B3%E5%AE%89%E5%85%A8
---

# 智跃人力资源管理系统 /resource/servs/file/zyconfig.txt 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0DkAlI9iGlNf7yBuXrS3oVtIbSkqszSlYhQ0kRYJWYwa92_Fnr5HThxDkJk09FnVlod4UmDtOaTuY4V1L0_fOoawjMAUkcKNpBqkcSksFwqh7zO7L62MNfZ33C3I7pvYWMZJPk9lFNBNi_Dhzv9dHzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：智跃人力资源管理系统
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

该漏洞为未授权访问漏洞，攻击者无需登录即可直接通过访问 /resource/servs/file/zyconfig.txt 文件，获取包含敏感配置信息的文档，导致敏感信息泄露，可能被用于进一步攻击或未经授权的数据访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4679514.html
- https://www.gm7.org/archives/341
- https://stemcellsclinical.com/vulnerability?page=3
- https://wiki.shikangsi.com/list/wiki/
- https://cn-sec.com/archives/tag/%E8%87%B3%E5%AE%89%E5%85%A8
