---
title: Vivotek摄像头远程栈溢出漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: ''
published: '2026-10-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Od3C1WQyd4dnD9Wvzk7LG1NL-veOLS3nNwH5MbLgbfBUEQoUflsKUwCEaqBUXAjRrbf6-vFofoZekMDA7h_GYQ
references:
- https://www.ddpoc.com/DVB-2026-11891.html
---

# Vivotek摄像头远程栈溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Od3C1WQyd4dnD9Wvzk7LG1NL-veOLS3nNwH5MbLgbfBUEQoUflsKUwCEaqBUXAjRrbf6-vFofoZekMDA7h_GYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **收录日期**：2026-10-30
- **PoC 状态**：Not yet public

## 描述

2017年11月披露的vivotek的一个栈溢出漏洞，漏洞发生在其固件中的httpd服务，其未对用户post的数据长度做校验，导致攻击者可以发送特定的数据使摄像头进程崩溃，甚至任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11891.html
