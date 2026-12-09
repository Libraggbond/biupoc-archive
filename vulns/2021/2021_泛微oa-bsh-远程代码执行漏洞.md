---
title: 泛微OA Bsh 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 泛微
product: 泛微OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vxbq4_sLoxLZdAnmClUCXWUagHphiFNVF8CwYKN2qiYHcpfQkcIkYlrOjbHNc8sZedaqT5iv1f_RAvKF0CQoWw
references:
- https://www.ddpoc.com/DVB-2021-2133.html
---

# 泛微OA Bsh 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vxbq4_sLoxLZdAnmClUCXWUagHphiFNVF8CwYKN2qiYHcpfQkcIkYlrOjbHNc8sZedaqT5iv1f_RAvKF0CQoWw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：泛微OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

泛微OA远程代码执行漏洞，泛微e-cology OA系统的JAVABeanshell接口可被未授权访问，攻击者调用该Beanshell接口，可构造特定的HTTP请求绕过泛微本身一些安全限制从而达成远程命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2133.html
