---
title: fastjson v1.2.47 反序列化漏洞
cve: ''
severity: 低危
type: 远程命令执行
vendor: ''
product: JSON
published: '2021-11-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v_9H7eOoLEwB_USPzFm4rW5RCJFXn8TeEIxTlWIoz7hgirM9e73yl3oMAHDpAKBALbJUe-2B5j5yveUa
references:
- https://www.ddpoc.com/DVB-2021-2992.html
---

# fastjson v1.2.47 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v_9H7eOoLEwB_USPzFm4rW5RCJFXn8TeEIxTlWIoz7hgirM9e73yl3oMAHDpAKBALbJUe-2B5j5yveUa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：远程命令执行
- **影响产品**：JSON
- **收录日期**：2021-11-09
- **PoC 状态**：Not yet public

## 描述

探测存在fastjsonFastjson是阿里巴巴公司开源的一款json解析器，其性能优越，被广泛应用于各大厂商的Java项目中。fastjson于1.2.24版本后增加了反序列化白名单，而在1.2.48以前的版本中，攻击者可以利用特殊构造的json字符串绕过白名单检测，成功执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2992.html
