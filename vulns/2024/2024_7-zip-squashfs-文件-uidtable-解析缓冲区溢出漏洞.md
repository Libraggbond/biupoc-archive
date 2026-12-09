---
title: 7-Zip SquashFS 文件 UidTable 解析缓冲区溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: 7-Zip
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rFgB-kAHOICbwKN5i9Ws2DJI7XGmT8-RqoriE5w9qmOirSrO-RdcHNR6WjurA_xvOdLtQLeSfq9xMWCMWqkY8RE-kTgo_k7AsCoswBKoMZMS4xNJ4A
references:
- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=741060
---

# 7-Zip SquashFS 文件 UidTable 解析缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rFgB-kAHOICbwKN5i9Ws2DJI7XGmT8-RqoriE5w9qmOirSrO-RdcHNR6WjurA_xvOdLtQLeSfq9xMWCMWqkY8RE-kTgo_k7AsCoswBKoMZMS4xNJ4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：7-Zip
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

7-Zip中发现一个远程代码执行漏洞。该漏洞是由于解析SquashFS文件时缺乏合理的输入验证造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=741060
