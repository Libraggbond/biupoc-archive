---
title: Ruby on Rails 反序列化远程代码执行漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: ''
product: Ruby
published: '2020-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/50UGoEil0srywe_OBuZtMQFFMCKmWgkaS_AmTeCl-BlkV0L2sEoWqtLWGgREa3sk6WuoqfoM14za_P4jZgxF8WfWsoDoeB1TPyvaRvk
references:
- https://zone.ci/aliyun/ali_nvd/115633.html
- https://github.com/laffray/ruby-RCE-CVE-2019-5420-
- https://www.anquanke.com/post/id/163962
- https://nosec.org/m/share/2723.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-8165/
- https://www.thezdi.com/blog/2019/6/20/remote-code-execution-via-ruby-on-rails-active-storage-insecure-deserialization
- https://www.elttam.com/blog/ruby-deserialization/
- https://devcraft.io/2021/01/07/universal-deserialisation-gadget-for-ruby-2-x-3-x.html
- https://staaldraad.github.io/post/2021-01-09-universal-rce-ruby-yaml-load-updated/
- https://www.rapid7.com/db/modules/exploit/multi/http/rails_secret_deserialization/
- https://discuss.rubyonrails.org/t/cve-2022-32224-possible-rce-escalation-bug-with-serialized-columns-in-active-record/81017
- https://github.com/advisories/GHSA-3hhc-qp5v-9p2j
---

# Ruby on Rails 反序列化远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/50UGoEil0srywe_OBuZtMQFFMCKmWgkaS_AmTeCl-BlkV0L2sEoWqtLWGgREa3sk6WuoqfoM14za_P4jZgxF8WfWsoDoeB1TPyvaRvk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：Ruby
- **收录日期**：2020-06-20
- **PoC 状态**：Not yet public

## 描述

Ruby on Rails是Rails团队的一套基于Ruby语言的开源Web应用框架。 Ruby on Rails 5.2.5之前版本和6.0.4之前版本中存在代码问题漏洞。攻击者可利用该漏洞将不受信任的Ruby对象注入到Web应用程序，执行代码或造成其他危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/115633.html
- https://github.com/laffray/ruby-RCE-CVE-2019-5420-
- https://www.anquanke.com/post/id/163962
- https://nosec.org/m/share/2723.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-8165/
- https://www.thezdi.com/blog/2019/6/20/remote-code-execution-via-ruby-on-rails-active-storage-insecure-deserialization
- https://www.elttam.com/blog/ruby-deserialization/
- https://devcraft.io/2021/01/07/universal-deserialisation-gadget-for-ruby-2-x-3-x.html
- https://staaldraad.github.io/post/2021-01-09-universal-rce-ruby-yaml-load-updated/
- https://www.rapid7.com/db/modules/exploit/multi/http/rails_secret_deserialization/
- https://discuss.rubyonrails.org/t/cve-2022-32224-possible-rce-escalation-bug-with-serialized-columns-in-active-record/81017
- https://github.com/advisories/GHSA-3hhc-qp5v-9p2j
