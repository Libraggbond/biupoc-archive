---
title: fastjson v1.2.24 反序列化漏洞
cve: ''
severity: 低危
type: 远程命令执行
vendor: ''
product: JSON
published: '2021-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9wZPh854tOZmACI2LUpmTPH0hG6i9VfHPlGxAHvDB-qgFwGy9yLZe8raftGoDecidL3Y6DkKYIy11vwu
references:
- https://www.ddpoc.com/DVB-2021-2928.html
---

# fastjson v1.2.24 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9wZPh854tOZmACI2LUpmTPH0hG6i9VfHPlGxAHvDB-qgFwGy9yLZe8raftGoDecidL3Y6DkKYIy11vwu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：远程命令执行
- **影响产品**：JSON
- **收录日期**：2021-10-12
- **PoC 状态**：Not yet public

## 描述

fastjson在解析json的过程中，支持使用autoType来实例化某一个具体的类，并调用该类的set/get方法来访问属性。通过查找代码中相关的方法，即可构造出一些恶意利用链。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2928.html
