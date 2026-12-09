---
title: 云安宝-云匣子 ssoToolReport 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: 云安宝 云匣子
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uUz9_Wvc9VbZr4WA2Rf3nrMguM3wMpoIyBbxYod6mg1Da_ul7vatL0WQtx3RsNhS9JbsL1xcyFFj1GqYTHm3rk_ob5ZhO1avF7ix-Q3CWA
references:
- https://www.lmboke.com/archives/lou-dong-yu-jing-yun-xia-zi-fan-xu-lie-hua-lou-dong
- https://cn-sec.com/archives/2821016.html
- https://github.com/zan8in/wy876-POC/blob/main/%E4%BA%91%E5%8C%A3%E5%AD%90%E5%A0%A1%E5%9E%92%E6%9C%BA/%E4%BA%91%E5%8C%A3%E5%AD%90%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ssoToolReport%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%91%E5%8C%A3%E5%AD%90%E5%A0%A1%E5%9E%92%E6%9C%BAfastjson%E6%BC%8F%E6%B4%9E.md
- https://ask.csdn.net/questions/9332118
---

# 云安宝-云匣子 ssoToolReport 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uUz9_Wvc9VbZr4WA2Rf3nrMguM3wMpoIyBbxYod6mg1Da_ul7vatL0WQtx3RsNhS9JbsL1xcyFFj1GqYTHm3rk_ob5ZhO1avF7ix-Q3CWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：云安宝 云匣子
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.lmboke.com/archives/lou-dong-yu-jing-yun-xia-zi-fan-xu-lie-hua-lou-dong
- https://cn-sec.com/archives/2821016.html
- https://github.com/zan8in/wy876-POC/blob/main/%E4%BA%91%E5%8C%A3%E5%AD%90%E5%A0%A1%E5%9E%92%E6%9C%BA/%E4%BA%91%E5%8C%A3%E5%AD%90%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ssoToolReport%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%91%E5%8C%A3%E5%AD%90%E5%A0%A1%E5%9E%92%E6%9C%BAfastjson%E6%BC%8F%E6%B4%9E.md
- https://ask.csdn.net/questions/9332118
