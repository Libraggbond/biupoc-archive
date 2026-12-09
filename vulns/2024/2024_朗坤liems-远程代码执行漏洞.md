---
title: 朗坤Liems 远程代码执行漏洞
cve: ''
severity: 严重
type: 文件写入
vendor: ''
product: 朗坤LiEMS
published: '2024-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-HQff9J5M0bcxreSeOC3eXjsK5JntPYfzZWw9qFlXWVw4id-N7NdhmG57f8Bb2ZSe-eTelSKD-bYLDKq5BK5
references:
- https://www.secevery.com/toBugInfo?id=1859905907834273793
- https://security.zone.ci/aliyun/ali_nonvd/243326.html
- https://zone.ci/aliyun/ali_highrisk/306018.html
- https://www.ddpoc.com/DVB-2021-2423.html
---

# 朗坤Liems 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-HQff9J5M0bcxreSeOC3eXjsK5JntPYfzZWw9qFlXWVw4id-N7NdhmG57f8Bb2ZSe-eTelSKD-bYLDKq5BK5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件写入
- **影响产品**：朗坤LiEMS
- **收录日期**：2024-08-08
- **PoC 状态**：Not yet public

## 描述

文件写入漏洞是指攻击者通过某种方式向服务器写入恶意文件，从而可能导致服务器被控制、数据被篡改或删除、服务被中断等严重后果。这种漏洞通常是由于应用程序对用户输入的文件名、路径或内容没有进行严格的验证和过滤，或者对文件上传功能的权限控制不够严格，使得攻击者能够上传恶意脚本或修改服务器上的文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1859905907834273793
- https://security.zone.ci/aliyun/ali_nonvd/243326.html
- https://zone.ci/aliyun/ali_highrisk/306018.html
- https://www.ddpoc.com/DVB-2021-2423.html
