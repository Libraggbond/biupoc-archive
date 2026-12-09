---
title: 用友时空KSOA PrintZPYG.jsp SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 用友
product: 用友时空KSOA
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LkrFlkq16BJ3tK8kuDCjAhVug7dusfzB5-SP35o7a7v_1XXryJfxuJ757CgWrXW1hBPwhr_Q4hg7Xh29DtyLbnlOG3vvrJyh_A
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZPYG.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7708.html
- https://www.cnblogs.com/fengzun/articles/18335753
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZPYG.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友时空KSOA PrintZPYG.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LkrFlkq16BJ3tK8kuDCjAhVug7dusfzB5-SP35o7a7v_1XXryJfxuJ757CgWrXW1hBPwhr_Q4hg7Xh29DtyLbnlOG3vvrJyh_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：用友时空KSOA
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

用友时空KSOA存在SQL注入漏洞。此漏洞是由于PrintZPYG.jsp对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZPYG.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7708.html
- https://www.cnblogs.com/fengzun/articles/18335753
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZPYG.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
