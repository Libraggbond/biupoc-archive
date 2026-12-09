---
title: Smartbi 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: smartbi
product: Smartbi
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JimIkj-9-C8MKaPX7yqrobdJ8SfFfnJwk6pjsB6t5qdwUcxkqcuSqiLWhkqpGOG1
references:
- https://www.secevery.com/toBugInfo?id=1864941568354205698
- http://www.ol4three.com/2021/01/18/WEB/Exploit/Smartbi-%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/smartbi/smartbi-default-login.yaml
- https://bbs.chaitin.cn/topic/553
- https://github.com/zan8in/pocwiki/blob/main/Smartbi_%E5%86%85%E7%BD%AE%E7%94%A8%E6%88%B7%E7%99%BB%E9%99%86%E7%BB%95%E8%BF%87.md
---

# Smartbi 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JimIkj-9-C8MKaPX7yqrobdJ8SfFfnJwk6pjsB6t5qdwUcxkqcuSqiLWhkqpGOG1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Smartbi
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

弱口令漏洞指的是系统中使用了简单、容易猜测或常见的密码，导致攻击者可以通过猜测或暴力破解的方式轻易获取账户权限，进而访问或控制受影响的系统资源。这种漏洞通常由于缺乏有效的密码策略或用户对安全意识的忽视造成。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1864941568354205698
- http://www.ol4three.com/2021/01/18/WEB/Exploit/Smartbi-%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/smartbi/smartbi-default-login.yaml
- https://bbs.chaitin.cn/topic/553
- https://github.com/zan8in/pocwiki/blob/main/Smartbi_%E5%86%85%E7%BD%AE%E7%94%A8%E6%88%B7%E7%99%BB%E9%99%86%E7%BB%95%E8%BF%87.md
