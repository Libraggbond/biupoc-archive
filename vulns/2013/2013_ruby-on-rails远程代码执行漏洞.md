---
title: Ruby on Rails远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Ruby
published: '2013-02-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mFTNfjARr99eGNsw_X0AiQl1B-dFn_T1mGikanURfIEMvx1JghjAMP5tUBBRwZ3X4hjSw3YwBFp0xRSvtXASJw
references:
- https://tttang.com/archive/538/
- https://fdlucifer.github.io/2023/04/15/CVE-2020-8163-RCE/
- https://www.anquanke.com/post/id/163962
- https://zone.ci/aliyun/ali_nvd/115633.html
- https://www.rapid7.com/db/modules/exploit/multi/http/rails_secret_deserialization/
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=845
- https://github.com/laffray/ruby-RCE-CVE-2019-5420-
- https://avd.aliyun.com/detail?id=AVD-2020-8163
- https://qkl.seebug.org/vuldb/ssvid-98326
- https://handball10.medium.com/from-self-xss-to-rce-in-ruby-on-rails-1f9f2d33c1cb
- https://www.exploit-db.com/exploits/40561
- https://www.opswat.com/blog/critical-cve-2025-24293-in-ruby-on-rails-active-storage-rce-discovered-by-opswat-unit-515
- https://www.sentinelone.com/vulnerability-database/cve-2020-8163/
- https://github.com/mpgn/Rails-doubletap-RCE/blob/master/README.md
- https://www.thezdi.com/blog/2019/6/20/remote-code-execution-via-ruby-on-rails-active-storage-insecure-deserialization
- https://www.exploit-db.com/exploits/48716
---

# Ruby on Rails远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mFTNfjARr99eGNsw_X0AiQl1B-dFn_T1mGikanURfIEMvx1JghjAMP5tUBBRwZ3X4hjSw3YwBFp0xRSvtXASJw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Ruby
- **收录日期**：2013-02-13
- **PoC 状态**：Not yet public

## 描述

Ruby on Rails是一款Web应用程序框架，构建在Ruby语言之上。Ruby on Rails序列化属性处理代码存在漏洞。Active Record中的 serialize helper允许开发者把各种序列化对象存储到数据库中的BLOB栏中。对象使用YAML序列化和反序列化，如果开发者允许用户直接提供此属性值，攻击者可提交特制请求使应用程序反序列化任意YAML，可导致任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://tttang.com/archive/538/
- https://fdlucifer.github.io/2023/04/15/CVE-2020-8163-RCE/
- https://www.anquanke.com/post/id/163962
- https://zone.ci/aliyun/ali_nvd/115633.html
- https://www.rapid7.com/db/modules/exploit/multi/http/rails_secret_deserialization/
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=845
- https://github.com/laffray/ruby-RCE-CVE-2019-5420-
- https://avd.aliyun.com/detail?id=AVD-2020-8163
- https://qkl.seebug.org/vuldb/ssvid-98326
- https://handball10.medium.com/from-self-xss-to-rce-in-ruby-on-rails-1f9f2d33c1cb
- https://www.exploit-db.com/exploits/40561
- https://www.opswat.com/blog/critical-cve-2025-24293-in-ruby-on-rails-active-storage-rce-discovered-by-opswat-unit-515
- https://www.sentinelone.com/vulnerability-database/cve-2020-8163/
- https://github.com/mpgn/Rails-doubletap-RCE/blob/master/README.md
- https://www.thezdi.com/blog/2019/6/20/remote-code-execution-via-ruby-on-rails-active-storage-insecure-deserialization
- https://www.exploit-db.com/exploits/48716
