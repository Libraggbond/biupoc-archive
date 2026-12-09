---
title: WordPress WPvivid Backup插件PHAR不安全的反序列化漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: wordpress
product: WordPress
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pFFJ5VUreym-vfrbXqQzwLXA-xK28QmePKu8Xt_RNvhVPfACq5QvUAcPNbE1uChoxWsV2Lnbwk-MFscGOcB8C8gdCq4sONJQPgzoN9LfEvtREXjxhfRybJjG6A
references: []
---

# WordPress WPvivid Backup插件PHAR不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pFFJ5VUreym-vfrbXqQzwLXA-xK28QmePKu8Xt_RNvhVPfACq5QvUAcPNbE1uChoxWsV2Lnbwk-MFscGOcB8C8gdCq4sONJQPgzoN9LfEvtREXjxhfRybJjG6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：WordPress
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

WordPress WPvivid Backup 插件中存在PHAR反序列化漏洞，该漏洞是由于应用对tree_node[node][id]或者tree_node[path]参数的值验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
