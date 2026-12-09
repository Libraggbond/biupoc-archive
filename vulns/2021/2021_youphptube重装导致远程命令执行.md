---
title: youphptube重装导致远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VqtAVrM5V7zfAauGKshbQxgjHgngfbvRi-J4Z0RJvmKaNSU4AOB3BI5rKXh-nCsNtt8l8UyhUFgVlTOCIpuna3DaJQ
references:
- https://www.ddpoc.com/DVB-2021-2260.html
---

# youphptube重装导致远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VqtAVrM5V7zfAauGKshbQxgjHgngfbvRi-J4Z0RJvmKaNSU4AOB3BI5rKXh-nCsNtt8l8UyhUFgVlTOCIpuna3DaJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

youphptube是国外比较知名的一款音频和视频管理软件。在7.5之前的版本中没有限制对Install重装的限制，攻击者可通过重装重置系统管理员密码或者通过将global参数salt的值设为恶意代码执行远程命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2260.html
