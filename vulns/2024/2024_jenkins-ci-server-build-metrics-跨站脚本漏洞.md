---
title: Jenkins CI Server build-metrics 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: jenkins
product: Jenkins
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O5OtnLGKRNNa-aWbJls4sGw7XPX_KgL3a3oaF9GH2ytz37LvyjjNJaDYni2tDxfuTmMQ5pcnx1VRLoaVU3ciipTphDlIEPFvc4r7BF4
references: []
---

# Jenkins CI Server build-metrics 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O5OtnLGKRNNa-aWbJls4sGw7XPX_KgL3a3oaF9GH2ytz37LvyjjNJaDYni2tDxfuTmMQ5pcnx1VRLoaVU3ciipTphDlIEPFvc4r7BF4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Jenkins
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

Jenkins CI的build-metrics插件中存在一个跨站脚本漏洞，该漏洞是由于用于渲染build-metrics插件的输出的模板禁用HTML转义导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
