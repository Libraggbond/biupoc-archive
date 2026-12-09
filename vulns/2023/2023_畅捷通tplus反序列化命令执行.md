---
title: 畅捷通TPlus反序列化命令执行
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: 用友
product: 畅捷通T+
published: '2023-06-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H6fxRy3VlGgAmhpVROtszz5XOMSmEiDHDeWF4C65la688hCV5uKLMm2-S0MWT0lM3qW7jRTzucjRtEwKvwKmw6o
references:
- https://www.ddpoc.com/DVB-2023-4566.html
---

# 畅捷通TPlus反序列化命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H6fxRy3VlGgAmhpVROtszz5XOMSmEiDHDeWF4C65la688hCV5uKLMm2-S0MWT0lM3qW7jRTzucjRtEwKvwKmw6o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：畅捷通T+
- **收录日期**：2023-06-26
- **PoC 状态**：Not yet public

## 描述

畅捷通 T+是一款基于互联网的新型企业管理软件，功能模块包括：财务管理、采购管理、库存管理等。主要针对中小型工贸和商贸企业的财务业务一体化应用，融入了社交化、移动化、物联网、电子商务、互联网信息订阅等元素。在.NET处理Ajax应用的时候，通常序列化功能由JavaSerializer类提供，它是.NET2.0之后内部实现的序列化功能的类，位于命名空间System.Web..Serialization、通过System.Web.Extensions引用，让开发者轻松实现.Net中所有类型和Json数据之间的转换，但在某些场景下开发者使用Deserialize或DeserializeObject方法处理不安全的Json数据时会造成反序列化攻击从而实现远程RCE漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4566.html
