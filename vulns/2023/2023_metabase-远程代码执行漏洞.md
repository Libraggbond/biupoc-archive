---
title: Metabase 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: metabase
product: Metabase
published: '2023-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0hoSNWgkyTLXbj33C9xBuJQTWrT5lei9bRwPpkEsd3aopJDFXIJcYuNbr0n01He898nAwhTk5VrN4qZv
references:
- https://github.com/ibaiw/2023Hvv/blob/main/Metabase%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Metabase-%E6%9C%AA%E6%8E%88%E6%9D%83-JDBC-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-38646.md
- https://blog.csdn.net/xuandao_ahfengren/article/details/141123966
- https://www.cnblogs.com/websec80/articles/18072764
- https://zhuanlan.zhihu.com/p/647583696
- https://rivers.chaitin.cn/blog/cq9k4ch0lnechd245jbg
- https://cloud.tencent.com/developer/article/2326776
- https://rce.moe/2023/07/28/Metabase-CVE-2023-38646/
- https://www.venustech.com.cn/new_type/aqtg/20230802/26008.html
- https://avd.aliyun.com/detail?id=AVD-2023-38646
- https://www.sentinelone.com/vulnerability-database/cve-2023-37470/
- https://www.h3c.com/cn/d_202309/1930891_30003_0.htm
- https://zhuanlan.zhihu.com/p/647355511
- https://blog.nsfocus.net/metabasecve-2023-37470/
- https://peiqi.wgpsec.org/wiki/webapp/Metabase/Metabase%20validate%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2023-38646.html
- https://www.secrss.com/articles/57040?app=1
- https://www.metabase.com/blog/vulnerability-post-mortem
- https://www.exploit-db.com/exploits/51797
- https://github.com/m3m0o/metabase-pre-auth-rce-poc
- https://infosecwriteups.com/cve-2023-38646-metabase-pre-auth-rce-866220684396
---

# Metabase 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0hoSNWgkyTLXbj33C9xBuJQTWrT5lei9bRwPpkEsd3aopJDFXIJcYuNbr0n01He898nAwhTk5VrN4qZv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Metabase
- **收录日期**：2023-07-22
- **PoC 状态**：Not yet public

## 描述

Metabase是一个开源的数据分析和可视化工具，它可以帮助用户轻松地连接到各种数据源，包括数据库、云服务和API，然后使用直观的界面进行数据查询、分析和可视化。Metabase 在 0.46.6.1 版本之前的开源版本和 1.46.6.1 版本之前的企业版本中存在远程代码执行漏洞，可导致攻击者在服务器上以运行 Metabase 服务器的权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2023Hvv/blob/main/Metabase%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Metabase-%E6%9C%AA%E6%8E%88%E6%9D%83-JDBC-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-38646.md
- https://blog.csdn.net/xuandao_ahfengren/article/details/141123966
- https://www.cnblogs.com/websec80/articles/18072764
- https://zhuanlan.zhihu.com/p/647583696
- https://rivers.chaitin.cn/blog/cq9k4ch0lnechd245jbg
- https://cloud.tencent.com/developer/article/2326776
- https://rce.moe/2023/07/28/Metabase-CVE-2023-38646/
- https://www.venustech.com.cn/new_type/aqtg/20230802/26008.html
- https://avd.aliyun.com/detail?id=AVD-2023-38646
- https://www.sentinelone.com/vulnerability-database/cve-2023-37470/
- https://www.h3c.com/cn/d_202309/1930891_30003_0.htm
- https://zhuanlan.zhihu.com/p/647355511
- https://blog.nsfocus.net/metabasecve-2023-37470/
- https://peiqi.wgpsec.org/wiki/webapp/Metabase/Metabase%20validate%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2023-38646.html
- https://www.secrss.com/articles/57040?app=1
- https://www.metabase.com/blog/vulnerability-post-mortem
- https://www.exploit-db.com/exploits/51797
- https://github.com/m3m0o/metabase-pre-auth-rce-poc
- https://infosecwriteups.com/cve-2023-38646-metabase-pre-auth-rce-866220684396
