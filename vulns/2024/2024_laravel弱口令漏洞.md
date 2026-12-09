---
title: Laravel弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: laravel
product: Laravel
published: '2024-11-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZsFbkxVZ1HSAgbK71G_UZ1Puw3uVj_63RpPAHLTUt2lyodxPM5JGy3GqTknExzo
references:
- https://www.secevery.com/toBugInfo?id=1858811183627026434
- https://pentest-testing-corp.medium.com/fix-weak-password-policies-in-laravel-a-comprehensive-guide-119da2a74c90
- https://dev.to/pentest_testing_corp/weak-password-policies-in-laravel-a-security-guide-36i8
- https://www.pentesttesting.com/fix-weak-password-policy-in-laravel/
- https://www.acunetix.com/vulnerabilities/web/laravel-framework-weak-secret-key/
- https://stephenreescarter.net/talks/hacking-laravel/
---

# Laravel弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZsFbkxVZ1HSAgbK71G_UZ1Puw3uVj_63RpPAHLTUt2lyodxPM5JGy3GqTknExzo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：Laravel
- **收录日期**：2024-11-19
- **PoC 状态**：Not yet public

## 描述

弱口令漏洞指的是系统中使用了简单、容易猜测或常见的密码，导致攻击者可以通过猜测或暴力破解的方式轻易获取账户权限，进而访问或控制受影响的系统资源。这种漏洞通常由于缺乏有效的密码策略或用户对安全意识的忽视造成。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1858811183627026434
- https://pentest-testing-corp.medium.com/fix-weak-password-policies-in-laravel-a-comprehensive-guide-119da2a74c90
- https://dev.to/pentest_testing_corp/weak-password-policies-in-laravel-a-security-guide-36i8
- https://www.pentesttesting.com/fix-weak-password-policy-in-laravel/
- https://www.acunetix.com/vulnerabilities/web/laravel-framework-weak-secret-key/
- https://stephenreescarter.net/talks/hacking-laravel/
