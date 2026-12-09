---
title: 蓝凌OA sysSearchMain.do 存在XMLDecode 反序列化漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: landray
product: 蓝凌EKP
published: '2022-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ue1HswvKb25L_GXpo_DEfrda4sFOHOEnJTnOWoRkR6NlPhxiVkcUdwmMqpVzyS36G1jUmWhBBeb6Im2yN3-TpbwqjrcQ5XVs7TCQ2pyA7twCiRftuP6W
references:
- https://stack.chaitin.com/vuldb/detail/9c734835-8725-4b39-b52f-a25a4436af8b
---

# 蓝凌OA sysSearchMain.do 存在XMLDecode 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ue1HswvKb25L_GXpo_DEfrda4sFOHOEnJTnOWoRkR6NlPhxiVkcUdwmMqpVzyS36G1jUmWhBBeb6Im2yN3-TpbwqjrcQ5XVs7TCQ2pyA7twCiRftuP6W) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：蓝凌EKP
- **收录日期**：2022-04-26
- **PoC 状态**：Not yet public

## 描述

蓝凌OA sysSearchMain.do文件 存在任意文件写入漏洞，攻击者获取后台权限后可通过漏洞写入任意文件，也可以通过 custom.jsp 文件未授权写入恶意文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/9c734835-8725-4b39-b52f-a25a4436af8b
