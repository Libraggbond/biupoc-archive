---
title: 关于用友GRP-U8Cloud产品存在前台无条件远程命令执行漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友GRP-U8Cloud
published: '2026-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AX7L5afr8xraGEhd6G9lKZqnCtOvLoamOE0sdt8K_c6Ua2T2IoIOtMC4Fk6xPQDKnVM--KuOepovjybiqFf_APAyQKUuILMGaJmnnIqhuQVJz2-tFkaOXPKewo3fna0hFkpl-k8VvEDulrbnBw0rm9IfZwU
references:
- https://security.yonyou.com/#/noticeInfo?id=742
- https://www.secrss.com/articles/83964
- https://cn-sec.com/archives/4573685.html
- https://cn-sec.com/archives/4512741.html
- https://security.yonyou.com/#/patchInfo?identifier=9695976d67dd4786badf91df6cb6578c
- https://www.ufida168.com/case_detail/2980.html
- https://cn-sec.com/archives/4573134.html
- https://sechub.in/view/3131697
- https://nosec.org/m/share/4561.html
- https://cn-sec.com/archives/1744957.html
---

# 关于用友GRP-U8Cloud产品存在前台无条件远程命令执行漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AX7L5afr8xraGEhd6G9lKZqnCtOvLoamOE0sdt8K_c6Ua2T2IoIOtMC4Fk6xPQDKnVM--KuOepovjybiqFf_APAyQKUuILMGaJmnnIqhuQVJz2-tFkaOXPKewo3fna0hFkpl-k8VvEDulrbnBw0rm9IfZwU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友GRP-U8Cloud
- **收录日期**：2026-07-07
- **PoC 状态**：Not yet public

## 描述

GRP-U8Cloud产品下fbpm-process/xxx接口存在前台SQL注入导致的命令执行漏洞，通过拼接，获取到部分服务器信息，存在安全风险。经过分析确认，相关接口对应的功能不对外提供服务，禁止外部的请求，可以彻底解决此漏洞相关安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.yonyou.com/#/noticeInfo?id=742
- https://www.secrss.com/articles/83964
- https://cn-sec.com/archives/4573685.html
- https://cn-sec.com/archives/4512741.html
- https://security.yonyou.com/#/patchInfo?identifier=9695976d67dd4786badf91df6cb6578c
- https://www.ufida168.com/case_detail/2980.html
- https://cn-sec.com/archives/4573134.html
- https://sechub.in/view/3131697
- https://nosec.org/m/share/4561.html
- https://cn-sec.com/archives/1744957.html
