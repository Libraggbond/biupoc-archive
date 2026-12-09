---
title: thinkphp3.2.x 代码执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: php
product: PHP
published: '2022-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IpvlZ7dTulJ_1V5H0Kc4Ad6wKQC-QEY_UFUUn_hD5ALibhfGf9GO-kTSkgIj5cQd9ih1
references:
- https://www.ddpoc.com/DVB-2022-3696.html
---

# thinkphp3.2.x 代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IpvlZ7dTulJ_1V5H0Kc4Ad6wKQC-QEY_UFUUn_hD5ALibhfGf9GO-kTSkgIj5cQd9ih1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：PHP
- **收录日期**：2022-06-20
- **PoC 状态**：Not yet public

## 描述

ThinkPHP是一套开源的、基于PHP的轻量级Web应用开发框架。该漏洞是在受影响的版本中，业务代码中如果模板赋值方法assign的第一个参数可控，则可导致模板文件路径变量被覆盖为携带攻击代码的文件路径，造成任意文件包含，执行任意代码。。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3696.html
