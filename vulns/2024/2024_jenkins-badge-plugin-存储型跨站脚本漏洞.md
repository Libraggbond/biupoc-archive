---
title: Jenkins Badge Plugin 存储型跨站脚本漏洞
cve: ''
severity: ''
type: XSS
vendor: jenkins
product: Jenkins
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rNEStqb83ydvWSNpwJbrufhCLxSAt1S6HPLJ3Y9PKGmy5SReGze8-cGd1lxlrR9NurCeGV3BRRa9yy_Ba4BYDbavzgxc-jJ4dkzn
references: []
---

# Jenkins Badge Plugin 存储型跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rNEStqb83ydvWSNpwJbrufhCLxSAt1S6HPLJ3Y9PKGmy5SReGze8-cGd1lxlrR9NurCeGV3BRRa9yy_Ba4BYDbavzgxc-jJ4dkzn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **漏洞类型**：XSS
- **影响产品**：Jenkins
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Jenkins Badge 插件中存在存储型跨站点脚本漏洞。此漏洞是由于应用程序对参数的验证不足，以及在创建 badge 时缺少对允许协议的检查导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
