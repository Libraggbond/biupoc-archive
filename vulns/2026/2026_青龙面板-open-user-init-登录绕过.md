---
title: 青龙面板 /open/user/init 登录绕过
cve: ''
severity: 严重
type: 鉴权绕过
vendor: ''
product: 青龙面板
published: '2026-02-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rluctIMPgF2mNekVlUM8o8Dex6xSQBo6G_t8yjJYYfSmBr-beblTWAS8U5736S9CGjTr4jse9ja-AXB9DM9AZcwaWLQ
references:
- https://github.com/whyour/qinglong/issues/2934
- https://zhuanlan.zhihu.com/p/2010711333633537126
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/qinglong-auth-bypass2rce/%E9%9D%92%E9%BE%99(qinglong)%E9%9D%A2%E6%9D%BF%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E8%87%B4%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C(RCE)%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E5%A4%8D%E7%8E%B0.md
- https://snyk.io/blog/qinglong-task-scheduler-rce-vulnerabilities/
- https://www.bleepingcomputer.com/news/security/hackers-exploit-rce-flaws-in-qinglong-task-scheduler-for-cryptomining/
- https://github.com/whyour/qinglong/issues/2933
---

# 青龙面板 /open/user/init 登录绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rluctIMPgF2mNekVlUM8o8Dex6xSQBo6G_t8yjJYYfSmBr-beblTWAS8U5736S9CGjTr4jse9ja-AXB9DM9AZcwaWLQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：鉴权绕过
- **影响产品**：青龙面板
- **收录日期**：2026-02-27
- **PoC 状态**：Not yet public

## 描述

青龙面板在/open/user/init中存在鉴权绕过，通过构造特殊请求可修改系统中用户密码实现接管

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/whyour/qinglong/issues/2934
- https://zhuanlan.zhihu.com/p/2010711333633537126
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/qinglong-auth-bypass2rce/%E9%9D%92%E9%BE%99(qinglong)%E9%9D%A2%E6%9D%BF%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E8%87%B4%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C(RCE)%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E5%A4%8D%E7%8E%B0.md
- https://snyk.io/blog/qinglong-task-scheduler-rce-vulnerabilities/
- https://www.bleepingcomputer.com/news/security/hackers-exploit-rce-flaws-in-qinglong-task-scheduler-for-cryptomining/
- https://github.com/whyour/qinglong/issues/2933
