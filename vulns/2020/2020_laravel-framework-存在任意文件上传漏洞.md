---
title: Laravel Framework 存在任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: laravel
product: Laravel
published: '2020-03-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RnMQKMeB7n1cvmddAbf6Xw9mZB6rgXVGLNFsgybzC1fIMSJgJYBTZrItFslyw9_r1w2e92YuNRNeDZ7jdKY0VP7TipXXhrLHRvJ0
references:
- https://www.cnblogs.com/xiaoyunxiaogang/p/16913350.html
- https://cloud.tencent.com/developer/article/2549704
- https://xygeni.io/zh-CN/blog/laravel-11-30-0-exploit-what-devs-must-patch-now/
- https://avd.aliyun.com/detail?id=AVD-2023-24249
- https://www.sentinelone.com/vulnerability-database/cve-2023-24249/
- https://securinglaravel.com/laravel-security-file-upload-vulnerability/
- https://nvd.nist.gov/vuln/detail/CVE-2023-24249
- https://hackerqwq.github.io/2021/09/15/laravel%20RCE%E6%BC%8F%E6%B4%9E-CVE-2021-3129-%E5%88%A9%E7%94%A8/
- https://learnku.com/laravel/t/87749
- https://www.exploit-db.com/exploits/49112
---

# Laravel Framework 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RnMQKMeB7n1cvmddAbf6Xw9mZB6rgXVGLNFsgybzC1fIMSJgJYBTZrItFslyw9_r1w2e92YuNRNeDZ7jdKY0VP7TipXXhrLHRvJ0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：Laravel
- **收录日期**：2020-03-26
- **PoC 状态**：Not yet public

## 描述

FrozenNode Laravel-Administrator是一款用于Laravel框架的管理界面生成器。 FrozenNode Laravel-Administrator 5.0.12及之前版本中存在代码问题漏洞。攻击者可借助文件上传功能利用该漏洞绕过安全限制，上传恶意文件，进而执行PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/xiaoyunxiaogang/p/16913350.html
- https://cloud.tencent.com/developer/article/2549704
- https://xygeni.io/zh-CN/blog/laravel-11-30-0-exploit-what-devs-must-patch-now/
- https://avd.aliyun.com/detail?id=AVD-2023-24249
- https://www.sentinelone.com/vulnerability-database/cve-2023-24249/
- https://securinglaravel.com/laravel-security-file-upload-vulnerability/
- https://nvd.nist.gov/vuln/detail/CVE-2023-24249
- https://hackerqwq.github.io/2021/09/15/laravel%20RCE%E6%BC%8F%E6%B4%9E-CVE-2021-3129-%E5%88%A9%E7%94%A8/
- https://learnku.com/laravel/t/87749
- https://www.exploit-db.com/exploits/49112
