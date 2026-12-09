---
title: Mozilla Firefox插件参数EnsureCachedAttrParamArrays远程溢出漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: ''
product: Mozilla Firefox
published: '2010-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S90XPbEAF2X2ccZLH0K-bmfiyGu_rAqNlc9bUWLiYvZDB7c6sRkNLW6mht79TkaaMhhzZ3NOmpizdJqnk0r6w1Aiu-8nIoKXI4zhxiUrABR1g7ZWYZxZuoAKARXsxlSh2_dg
references:
- https://stack.chaitin.com/vuldb/detail/df816c8e-07b0-44a1-90e1-4d84ccbedd04
---

# Mozilla Firefox插件参数EnsureCachedAttrParamArrays远程溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S90XPbEAF2X2ccZLH0K-bmfiyGu_rAqNlc9bUWLiYvZDB7c6sRkNLW6mht79TkaaMhhzZ3NOmpizdJqnk0r6w1Aiu-8nIoKXI4zhxiUrABR1g7ZWYZxZuoAKARXsxlSh2_dg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：Mozilla Firefox
- **收录日期**：2010-07-31
- **PoC 状态**：Not yet public

## 描述

Firefox是一款非常流行的开源WEB浏览器。 Firefox解析特殊标签中子元素的方存在错误。应用会使用32位索引枚举元素，但存储到了16位有符整数，之后使用这个整数分配缓存空间。在传播缓存的时候就可能出现缓冲区溢出，导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/df816c8e-07b0-44a1-90e1-4d84ccbedd04
