---
title: 泛微 E-Office 10 /eoffice10/server/public/api/welink/welink-move 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: weaver
product: E-Office
published: '2023-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YiyItfd9zjGzR08dEYu25-03RR3pb9Y7OH_3rP_MbuDEQDMX5VGWvtLXIsRW4QBQCuFmWl7_a-jJT8vX0ONlcW3JMkh7RqFTJl3KLQB5axKFuLQse1ziBwHW7s3a26EVSpe8XprIQxwTgIrxgw
references:
- https://stack.chaitin.com/vuldb/detail/de280d34-2a28-436e-9446-c785a5f99422
---

# 泛微 E-Office 10 /eoffice10/server/public/api/welink/welink-move 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YiyItfd9zjGzR08dEYu25-03RR3pb9Y7OH_3rP_MbuDEQDMX5VGWvtLXIsRW4QBQCuFmWl7_a-jJT8vX0ONlcW3JMkh7RqFTJl3KLQB5axKFuLQse1ziBwHW7s3a26EVSpe8XprIQxwTgIrxgw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：E-Office
- **收录日期**：2023-09-26
- **PoC 状态**：Not yet public

## 描述

泛微 E-Office 10 在 10.0_20230821 版本之前存在远程代码执行漏洞，该漏洞是通过文件上传配合文件包含实现远程代码执行，攻击者可利用此漏洞上传恶意文件并控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/de280d34-2a28-436e-9446-c785a5f99422
