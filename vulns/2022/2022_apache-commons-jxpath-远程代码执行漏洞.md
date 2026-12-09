---
title: Apache Commons JXPath 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: apache
product: Apache Commons JXPath
published: '2022-10-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xQDay3nlNlTmXKg0lAum4Ep_LYbBN89PlDX8MzvF7lJztEgYEEwgR5_ZZLnSiQvHyvck2zNStLy6xXLqhAOFwwZnbwyQsm4eBw
references:
- https://www.anquanke.com/post/id/281941
- https://avd.aliyun.com/detail?id=AVD-2022-41852
- https://github.com/apache/incubator-seata/issues/6010
- https://www.huidusec.com/about_news_detail31.html
- https://netc.shcmusic.edu.cn/2022/1010/c1811a45063/pagem.htm
- https://y4tacker.github.io/2022/10/13/year/2022/10/%E6%B5%85%E6%9E%90Apache-Commons-Jxpath%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E5%88%86%E6%9E%90-CVE-2022-41852/
- https://zhuanlan.zhihu.com/p/571482239
- https://www.huaweicloud.com/notice/2022/20221012161751257.html
- https://www.oscs1024.com/blog/2022/10/09/cve-2022-41852/
- https://blog.csdn.net/LJQClqjc/article/details/127207906
- https://hackinglab.cz/en/blog/remote-code-execution-in-jxpath-library-cve-2022-41852/
- https://issues.apache.org/jira/browse/JXPATH-201
- https://github.com/advisories/GHSA-wrx5-rp7m-mm49
- https://www.huaweicloud.com/intl/en-us/notice/20221013174912864.html
---

# Apache Commons JXPath 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xQDay3nlNlTmXKg0lAum4Ep_LYbBN89PlDX8MzvF7lJztEgYEEwgR5_ZZLnSiQvHyvck2zNStLy6xXLqhAOFwwZnbwyQsm4eBw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Apache Commons JXPath
- **收录日期**：2022-10-08
- **PoC 状态**：Not yet public

## 描述

Apache JXPath 在解析用户提供的XPath表达式时，若使用了JXPathContext中除compile和compilePath之外的函数来解析XPath表达式时，会导致远程代码执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/281941
- https://avd.aliyun.com/detail?id=AVD-2022-41852
- https://github.com/apache/incubator-seata/issues/6010
- https://www.huidusec.com/about_news_detail31.html
- https://netc.shcmusic.edu.cn/2022/1010/c1811a45063/pagem.htm
- https://y4tacker.github.io/2022/10/13/year/2022/10/%E6%B5%85%E6%9E%90Apache-Commons-Jxpath%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E5%88%86%E6%9E%90-CVE-2022-41852/
- https://zhuanlan.zhihu.com/p/571482239
- https://www.huaweicloud.com/notice/2022/20221012161751257.html
- https://www.oscs1024.com/blog/2022/10/09/cve-2022-41852/
- https://blog.csdn.net/LJQClqjc/article/details/127207906
- https://hackinglab.cz/en/blog/remote-code-execution-in-jxpath-library-cve-2022-41852/
- https://issues.apache.org/jira/browse/JXPATH-201
- https://github.com/advisories/GHSA-wrx5-rp7m-mm49
- https://www.huaweicloud.com/intl/en-us/notice/20221013174912864.html
