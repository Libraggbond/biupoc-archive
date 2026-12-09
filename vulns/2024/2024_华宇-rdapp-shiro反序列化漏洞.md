---
title: 华宇-rdapp shiro反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: apache
product: rdapp
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cLD8FhCJ8Vd-jAAz_kNkBEljBDh6T6GX-tB7ry8QwJ4uS6xlNNkEtY883hSVJdJdCLEJkk53KT0qYKvsxuaG
references:
- https://bbs.huaweicloud.com/blogs/396534
- https://www.cnblogs.com/panisme/p/12552838.html
- https://l3yx.github.io/2020/03/21/Shiro-1-2-4-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://github.com/fupinglee/ShiroScan
- https://zhuanlan.zhihu.com/p/699005643
- https://cloud.tencent.com/developer/article/1944738
- https://bacde.me/post/Apache-Shiro-Deserialize-Vulnerability/
- https://www.qwesec.com/2025/06/shiroVulnerability.html
- https://byesec.com/posts/950ba293.html
- https://forum.90sec.com/t/topic/1210
---

# 华宇-rdapp shiro反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cLD8FhCJ8Vd-jAAz_kNkBEljBDh6T6GX-tB7ry8QwJ4uS6xlNNkEtY883hSVJdJdCLEJkk53KT0qYKvsxuaG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：rdapp
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bbs.huaweicloud.com/blogs/396534
- https://www.cnblogs.com/panisme/p/12552838.html
- https://l3yx.github.io/2020/03/21/Shiro-1-2-4-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://github.com/fupinglee/ShiroScan
- https://zhuanlan.zhihu.com/p/699005643
- https://cloud.tencent.com/developer/article/1944738
- https://bacde.me/post/Apache-Shiro-Deserialize-Vulnerability/
- https://www.qwesec.com/2025/06/shiroVulnerability.html
- https://byesec.com/posts/950ba293.html
- https://forum.90sec.com/t/topic/1210
