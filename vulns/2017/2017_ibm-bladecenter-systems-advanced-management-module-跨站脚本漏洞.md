---
title: IBM BladeCenter Systems Advanced Management Module 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM BladeCenter Systems Advanced Management Module
published: '2017-03-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4SGYTzQPrDsrcT3QDqRtud8EjFg8wSr1zFrN7Qb5Hr6Rxy6jR_CajloA4ITLy6k15QGJB8_M4wT7fOFn5W_P-H5ixL5j9ErrWUl5EjZBNtLOYnP7Ql7AH1bKF9ehyg
references: []
---

# IBM BladeCenter Systems Advanced Management Module 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4SGYTzQPrDsrcT3QDqRtud8EjFg8wSr1zFrN7Qb5Hr6Rxy6jR_CajloA4ITLy6k15QGJB8_M4wT7fOFn5W_P-H5ixL5j9ErrWUl5EjZBNtLOYnP7Ql7AH1bKF9ehyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM BladeCenter Systems Advanced Management Module
- **收录日期**：2017-03-02
- **PoC 状态**：Not yet public

## 描述

IBM BladeCenter Systems是美国IBM公司的一套高性能刀片服务器系统。IBM BladeCenter Advanced Management Module（AMM）是其中的一个用于实现BladeCenter系统级刀片服务器管理的高级管理模块。 IBM BladeCenter Systems中的AMM BPET版本存在跨站脚本漏洞，该漏洞源于程序没有正确的验证用户提交的输入。远程攻击者可利用该漏洞向Web页面中注入恶意的脚本，窃取基于cookie的身份验证证书。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
