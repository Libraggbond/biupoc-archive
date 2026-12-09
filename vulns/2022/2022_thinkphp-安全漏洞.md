---
title: ThinkPHP 安全漏洞
cve: ''
severity: 高危
type: 其他
vendor: php
product: PHP
published: '2022-02-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NVUqmGcPjOEJU24QKhqtISMALZHvTJENN8veZwnaD8gbT6QUekJq80gBG6kLuw
references:
- https://zhuanlan.zhihu.com/p/671206687
- https://www.akamai.com/zh/blog/security-research/2024-thinkphp-applications-exploit-1-days-dama-webshell
- https://learnku.com/articles/21227
- https://www.cnblogs.com/F07on3/p/18994706
- https://avd.aliyun.com/product?prod=thinkphp
- https://github.com/anx0ing/thinkphp_scan
- https://www.secrss.com/articles/49907
- https://y4er.com/posts/thinkphp3-vuln/
- https://blog.takake.com/posts/10850/
- https://nvd.nist.gov/vuln/detail/CVE-2018-25270
- https://app.opencve.io/cve/?vendor=thinkphp
---

# ThinkPHP 安全漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NVUqmGcPjOEJU24QKhqtISMALZHvTJENN8veZwnaD8gbT6QUekJq80gBG6kLuw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2022-02-21
- **PoC 状态**：Not yet public

## 描述

顶想信息科技 ThinkPHP是中国顶想信息科技公司的一套基于PHP的、开源的、轻量级Web应用程序开发框架。 ThinkPHP 存在安全漏洞，该漏洞源于ThinkPHP 3.x存在远程代码执行(RCE)漏洞。攻击者可利用该漏洞通过index.php中的值[filename]，获得服务器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/671206687
- https://www.akamai.com/zh/blog/security-research/2024-thinkphp-applications-exploit-1-days-dama-webshell
- https://learnku.com/articles/21227
- https://www.cnblogs.com/F07on3/p/18994706
- https://avd.aliyun.com/product?prod=thinkphp
- https://github.com/anx0ing/thinkphp_scan
- https://www.secrss.com/articles/49907
- https://y4er.com/posts/thinkphp3-vuln/
- https://blog.takake.com/posts/10850/
- https://nvd.nist.gov/vuln/detail/CVE-2018-25270
- https://app.opencve.io/cve/?vendor=thinkphp
