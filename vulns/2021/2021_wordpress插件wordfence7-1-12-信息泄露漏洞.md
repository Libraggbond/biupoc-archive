---
title: Wordpress插件wordfence7.1.12-信息泄露漏洞
cve: ''
severity: 低危
type: 信息泄漏
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PycLKpQf59miCs0buraR1qLEjp6DkM2rMtONatwuo4AQJZStCeYydSK9m_a0dpXK1pqTomh5WPEBWLIOQg6sySKqhP0Y93aPtB8
references:
- https://www.ddpoc.com/DVB-2021-1704.html
---

# Wordpress插件wordfence7.1.12-信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PycLKpQf59miCs0buraR1qLEjp6DkM2rMtONatwuo4AQJZStCeYydSK9m_a0dpXK1pqTomh5WPEBWLIOQg6sySKqhP0Y93aPtB8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Wordpress wordfence插件 【涉及版本】wordfence版本<=7.12 【漏洞描述】Wordfence包括一个由防火墙构建的端点防火墙和恶意软件扫描器，是为了保护WordPress的最全面的WordPress安全解决方案。该插件的参数author存在信息泄露漏洞，当author参数为数组时，便会暴露出上一篇文章作者用户名，危害网站安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1704.html
