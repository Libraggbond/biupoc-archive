---
title: ThinkPHP _method 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: php
product: PHP
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yr7YbKIrHjTijS35SfzZAC_dfMz2lNsOozzX7Km2ciulKSnx5T5UYOsIUzQPmNRqvYTZqLli8O91ZpWfOvHkjjFiVyg
references:
- https://github.com/fofapro/vulfocus/blob/master/writeup/Thinkphp5.0.23%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/Thinkphp5.0.23%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C.md
- https://blog.csdn.net/Nai_zui_jiang/article/details/142032893
- https://developer.aliyun.com/article/1260384
- https://www.cnblogs.com/--kisaragi--/p/15315131.html
- https://blog.nsfocus.net/thinkphp-full-version-rce-vulnerability-analysis/
- https://blog.csdn.net/qq_67473072/article/details/131696323
- https://github.com/hongriSec/PHP-Audit-Labs/blob/master/Part2/ThinkPHP5/ThinkPHP5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E4%B9%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C10.md
- https://cloud.tencent.com/developer/article/1676328
- https://www.cnblogs.com/kalixcn/p/17664204.html
- https://seaii-blog.com/2019/01/14/%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/2019-01-14-ThinkPHP5_%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.sqyysec.com/ThinkPHP5.X%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://kylingit.com/blog/thinkphp-5.0.x-%E7%89%88%E6%9C%AC%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://github.com/vulhub/vulhub/blob/master/thinkphp/5.0.23-rce/README.md
- https://www.exploit-db.com/exploits/46150
- https://nvd.nist.gov/vuln/detail/CVE-2018-20062
- https://www.tenable.com/blog/thinkphp-remote-code-execution-vulnerability-used-to-deploy-variety-of-malware-cve-2018-20062
---

# ThinkPHP _method 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yr7YbKIrHjTijS35SfzZAC_dfMz2lNsOozzX7Km2ciulKSnx5T5UYOsIUzQPmNRqvYTZqLli8O91ZpWfOvHkjjFiVyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

ThinkPHP _method 代码注入漏洞指的是由于 ThinkPHP 框架中的 method 方法可以进行变量覆盖，通过覆盖类的核心属性 filter 攻击者可以调用 Request 类任意方法并构造利用链，从而导致远程代码执行漏洞。该漏洞会导致攻击者可以在服务器上执行任意的攻击代码，窃取服务器上的敏感信息甚至通过系统提权方式控制服务器，危害十分严重。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/fofapro/vulfocus/blob/master/writeup/Thinkphp5.0.23%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/Thinkphp5.0.23%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C.md
- https://blog.csdn.net/Nai_zui_jiang/article/details/142032893
- https://developer.aliyun.com/article/1260384
- https://www.cnblogs.com/--kisaragi--/p/15315131.html
- https://blog.nsfocus.net/thinkphp-full-version-rce-vulnerability-analysis/
- https://blog.csdn.net/qq_67473072/article/details/131696323
- https://github.com/hongriSec/PHP-Audit-Labs/blob/master/Part2/ThinkPHP5/ThinkPHP5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E4%B9%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C10.md
- https://cloud.tencent.com/developer/article/1676328
- https://www.cnblogs.com/kalixcn/p/17664204.html
- https://seaii-blog.com/2019/01/14/%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/2019-01-14-ThinkPHP5_%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.sqyysec.com/ThinkPHP5.X%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://kylingit.com/blog/thinkphp-5.0.x-%E7%89%88%E6%9C%AC%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://github.com/vulhub/vulhub/blob/master/thinkphp/5.0.23-rce/README.md
- https://www.exploit-db.com/exploits/46150
- https://nvd.nist.gov/vuln/detail/CVE-2018-20062
- https://www.tenable.com/blog/thinkphp-remote-code-execution-vulnerability-used-to-deploy-variety-of-malware-cve-2018-20062
