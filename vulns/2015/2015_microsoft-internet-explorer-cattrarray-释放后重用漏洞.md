---
title: Microsoft Internet Explorer CAttrArray 释放后重用漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: microsoft
product: Microsoft Internet Explorer
published: '2015-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WvM80Q5Js8A8L5JU8mjSir8cIDy9Gf0YRMpBTUHuXglwMlR0BA4FC3YcJ8g4lbvPp_1OfeyAlGGr1ndIOQEQUSaB1yG_qa59otkxKrCJjhdEx0-J-MMu
references:
- https://stack.chaitin.com/vuldb/detail/b6bc1bac-c848-4a80-9a21-a567df62f02d
---

# Microsoft Internet Explorer CAttrArray 释放后重用漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WvM80Q5Js8A8L5JU8mjSir8cIDy9Gf0YRMpBTUHuXglwMlR0BA4FC3YcJ8g4lbvPp_1OfeyAlGGr1ndIOQEQUSaB1yG_qa59otkxKrCJjhdEx0-J-MMu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2015-07-31
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer（IE）是美国微软（Microsoft）公司开发的一款Web浏览器，是Windows操作系统附带的默认浏览器。 Microsoft IE中存在释放后重用漏洞，该漏洞源于程序没有正确处理CAttrArray对象。攻击者可通过操纵文档中的元素，强制程序重用已被释放的指针利用该漏洞在当前进程上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b6bc1bac-c848-4a80-9a21-a567df62f02d
