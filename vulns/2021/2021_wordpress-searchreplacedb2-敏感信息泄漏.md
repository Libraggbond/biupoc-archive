---
title: wordpress_searchreplacedb2-敏感信息泄漏
cve: ''
severity: 中危
type: 信息泄漏
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S4P6_drYlE1in06tiv_-8qhkVZSRielf6hFe-U6kHfq0vLj34xFN0PpULifD5qv5J6G9dZBnk7Wrzgc1vvI86c8NrLVfWg
references:
- https://www.ddpoc.com/DVB-2021-1702.html
---

# wordpress_searchreplacedb2-敏感信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S4P6_drYlE1in06tiv_-8qhkVZSRielf6hFe-U6kHfq0vLj34xFN0PpULifD5qv5J6G9dZBnk7Wrzgc1vvI86c8NrLVfWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】WordPress 【漏洞描述】 searchreplacedb2连接数据库的脚本，然后可以指定数据库中user_email然后以其它字符串替换掉。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1702.html
