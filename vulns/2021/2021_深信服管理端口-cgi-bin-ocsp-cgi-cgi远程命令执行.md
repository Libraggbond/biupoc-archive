---
title: 深信服管理端口/cgi-bin/ocsp_cgi.cgi远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: 深信服
product: 深信服
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bWIADK_A_HqKEF69pXABldZaK2vEkjNeeeeUalGxJXT79du2IhEcn7EZfdChEB9lGtXuAIm5NbLgOwQnFW9v0yLp2U7jGXPPulIVm0txUaKngUveyQ
references:
- https://www.ddpoc.com/DVB-2021-2178.html
---

# 深信服管理端口/cgi-bin/ocsp_cgi.cgi远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bWIADK_A_HqKEF69pXABldZaK2vEkjNeeeeUalGxJXT79du2IhEcn7EZfdChEB9lGtXuAIm5NbLgOwQnFW9v0yLp2U7jGXPPulIVm0txUaKngUveyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：深信服
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

深信服VPN管理端存在远程代码执行，对接口/cgi-bin/ocsp_cgi.cgi传入的参数没有进行严格的过滤就传入了后端进行执行，导致攻击者可以构造特殊的请求代码达到任意代码执行的效果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2178.html
