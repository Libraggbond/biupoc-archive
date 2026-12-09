---
title: ThinkPHP InvokeFunction 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: php
product: PHP
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Nj9rHjkSzjc1f_tVD5y4jxPnHxaxjbZ0jGCZHrW2ZrpXBhdeElk5uYLrwGeSh_klo2VRDAUgVXu0AIV1GUlIEFcEHtglXXVRfvAX
references:
- https://stack.chaitin.com/vuldb/detail/5a075e93-dced-4a72-94b8-ce8a721d1bec
- https://learnku.com/articles/21227
- https://blog.csdn.net/yzl_007/article/details/119363619
- https://www.cnblogs.com/blankunbeaten/p/15061041.html
- https://zhuanlan.zhihu.com/p/53019744
- https://developer.aliyun.com/article/1260385
- https://pplsec.github.io/2019/02/16/ThinkPHP5.0Request%E7%B1%BB%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%9020190111/
- https://cloud.tencent.com/developer/article/1512631
- https://www.exploit-db.com/exploits/45978
- https://github.com/vulhub/vulhub/blob/master/thinkphp/5.0.23-rce/README.md
- https://www.vulncheck.com/advisories/thinkphp-remote-code-execution-via-invokefunction
- https://nvd.nist.gov/vuln/detail/CVE-2018-25270
- https://blog.thinkphp.cn/869075
---

# ThinkPHP InvokeFunction 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nj9rHjkSzjc1f_tVD5y4jxPnHxaxjbZ0jGCZHrW2ZrpXBhdeElk5uYLrwGeSh_klo2VRDAUgVXu0AIV1GUlIEFcEHtglXXVRfvAX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

ThinkPHP Controller 代码注入漏洞（漏洞编号：CNVD-2018-24942）指由于 ThinkPHP 框架对控制器名没有进行足够严格的安全检测，导致在没有开启强制路由的情况下，攻击者可以构造特定的请求在服务端注入恶意代码。该漏洞会导致攻击者可以在服务器上执行任意的攻击代码，窃取服务器上的敏感信息甚至通过系统提权方式控制服务器，危害十分严重。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5a075e93-dced-4a72-94b8-ce8a721d1bec
- https://learnku.com/articles/21227
- https://blog.csdn.net/yzl_007/article/details/119363619
- https://www.cnblogs.com/blankunbeaten/p/15061041.html
- https://zhuanlan.zhihu.com/p/53019744
- https://developer.aliyun.com/article/1260385
- https://pplsec.github.io/2019/02/16/ThinkPHP5.0Request%E7%B1%BB%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%9020190111/
- https://cloud.tencent.com/developer/article/1512631
- https://www.exploit-db.com/exploits/45978
- https://github.com/vulhub/vulhub/blob/master/thinkphp/5.0.23-rce/README.md
- https://www.vulncheck.com/advisories/thinkphp-remote-code-execution-via-invokefunction
- https://nvd.nist.gov/vuln/detail/CVE-2018-25270
- https://blog.thinkphp.cn/869075
