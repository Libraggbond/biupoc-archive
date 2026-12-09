---
title: WordPress 插件 jqueryFileTree queryFileTree.php 目录遍历漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: wordpress
product: WordPress
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SFxrTYxVN6B-fggQvfbcojXcl44ZoHR-lczal2VNjX22o2aCUYnMGA0XNGKLFryzs2i1_PA81uV7rPEsxUdBVhWU1Yfm5IQiO4trNepe2hHTAZ4
references: []
---

# WordPress 插件 jqueryFileTree queryFileTree.php 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SFxrTYxVN6B-fggQvfbcojXcl44ZoHR-lczal2VNjX22o2aCUYnMGA0XNGKLFryzs2i1_PA81uV7rPEsxUdBVhWU1Yfm5IQiO4trNepe2hHTAZ4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：WordPress
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

WordPress 插件 jqueryFileTree 存在目录遍历漏洞，此漏洞是由于应用程序queryFileTree.php没有对用户输入进行充分校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
