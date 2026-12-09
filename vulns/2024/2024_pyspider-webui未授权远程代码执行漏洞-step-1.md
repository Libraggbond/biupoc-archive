---
title: Pyspider_WebUI未授权远程代码执行漏洞 - Step 1
cve: ''
severity: 中危
type: Code-execution
vendor: ''
product: pyspider
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hNIf-zn7gqhVmSe-lC6Y30rcQz5W8XoTpCJf72p0BiUui1kodCxuKUXDZ9EV9WMicZXRqZZaQA0q0-q-FBD8QnClk7leaW67a_8-eZPv5w_LQRM
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Pyspider%20WebUI/Pyspider-WebUI%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E8%87%B4%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-02021-0674
- https://drivertom.blogspot.com/2019/06/pyspider-webuipocexp.html
---

# Pyspider_WebUI未授权远程代码执行漏洞 - Step 1

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hNIf-zn7gqhVmSe-lC6Y30rcQz5W8XoTpCJf72p0BiUui1kodCxuKUXDZ9EV9WMicZXRqZZaQA0q0-q-FBD8QnClk7leaW67a_8-eZPv5w_LQRM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：pyspider
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

Pyspider_WebUI存在远程代码执行漏洞。此漏洞是由于Pyspider_WebUI本身没有任何形式的验证机制并且允许远程执行python代码导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Pyspider%20WebUI/Pyspider-WebUI%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E8%87%B4%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-02021-0674
- https://drivertom.blogspot.com/2019/06/pyspider-webuipocexp.html
