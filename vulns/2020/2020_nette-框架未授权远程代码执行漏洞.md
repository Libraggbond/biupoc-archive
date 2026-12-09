---
title: Nette 框架未授权远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Nette框架
published: '2020-10-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/altJ1IUzEVQ7-XCW0KCasH5eqwaGo1XbsRlOJJRkTA1sNj251p-SgJ5HfZKr6bKdsEwATZMt5_52tkKCrXZZNMW8855YiaUt
references:
- https://avd.aliyun.com/detail?id=AVD-2020-15227
- https://qkl.seebug.org/vuldb/ssvid-98396
- https://blog.csdn.net/qq_48985780/article/details/121306554
- https://github.com/huike007/penetration_poc/blob/master/books/Nette%E6%A1%86%E6%9E%B6%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C(CVE-2020-15227).md
- https://cloud.baidu.com/article/292312
- https://nvd.nist.gov/vuln/detail/CVE-2020-15227
- https://blog.nette.org/en/cve-2020-15227-potential-remote-code-execution-vulnerability
- https://github.com/nette/application/security/advisories/GHSA-8gv3-3j7f-wg94
- https://pentest-tools.com/vulnerabilities-exploits/nette-framework-remote-code-execution_2542
- https://www.sentinelone.com/vulnerability-database/cve-2020-15227
- https://www.acunetix.com/vulnerabilities/web/nette-framework-php-code-injection-via-callback/
---

# Nette 框架未授权远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/altJ1IUzEVQ7-XCW0KCasH5eqwaGo1XbsRlOJJRkTA1sNj251p-SgJ5HfZKr6bKdsEwATZMt5_52tkKCrXZZNMW8855YiaUt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Nette框架
- **收录日期**：2020-10-02
- **PoC 状态**：Not yet public

## 描述

Nette是个人开发者的一个基于组件的事件驱动 PHP 框架。 Nette 存在代码注入漏洞，该漏洞源于外部输入数据构造代码段的过程中，网络系统或产品未正确过滤其中的特殊元素。攻击者可利用该漏洞生成非法的代码段，修改网络系统或组件的预期的执行控制流。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2020-15227
- https://qkl.seebug.org/vuldb/ssvid-98396
- https://blog.csdn.net/qq_48985780/article/details/121306554
- https://github.com/huike007/penetration_poc/blob/master/books/Nette%E6%A1%86%E6%9E%B6%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C(CVE-2020-15227).md
- https://cloud.baidu.com/article/292312
- https://nvd.nist.gov/vuln/detail/CVE-2020-15227
- https://blog.nette.org/en/cve-2020-15227-potential-remote-code-execution-vulnerability
- https://github.com/nette/application/security/advisories/GHSA-8gv3-3j7f-wg94
- https://pentest-tools.com/vulnerabilities-exploits/nette-framework-remote-code-execution_2542
- https://www.sentinelone.com/vulnerability-database/cve-2020-15227
- https://www.acunetix.com/vulnerabilities/web/nette-framework-php-code-injection-via-callback/
