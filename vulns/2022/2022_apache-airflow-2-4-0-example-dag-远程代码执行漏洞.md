---
title: Apache Airflow < 2.4.0 example dag 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache Airflow
published: '2022-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/99TzbgY3g1crOJT5ycGyGDr3VtKaRGlAQxbpd_Wc_6na_diblpMJezWOa4_cf4MkTSxK8hqZrWEDjOW6rt6dtYnlMrYk55laqtueaMnRA8JqnUHI4Z0
references:
- https://www.cnblogs.com/xiangpasama/p/16952833.html
- https://zhuanlan.zhihu.com/p/687753427
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Apache-Airflow-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2022-40127.md
- https://zone.ci/aliyun/ali_highrisk/11043.html
- https://zhuanlan.zhihu.com/p/584383070
- https://juejin.cn/post/7175138544012984379
- https://www.vicarius.io/vsociety/posts/rce-via-example-dag-in-apache-airflow-cve-2022-40127
- https://blog.csdn.net/sycamorelg/article/details/125601941
- https://mrxn.net/jswz/701.html
- https://github.com/Mr-xn/CVE-2022-40127
- https://hackerone.com/reports/1776476
- https://github.com/jakabakos/CVE-2022-40127-Airflow-RCE
- https://pentest-tools.com/vulnerabilities-exploits/airflow-240-remote-code-execution_3147
- https://nvd.nist.gov/vuln/detail/CVE-2022-40127
- https://lists.apache.org/thread/cf132hgm6jvzvsbpsozl3plf1r4cwysy
---

# Apache Airflow < 2.4.0 example dag 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/99TzbgY3g1crOJT5ycGyGDr3VtKaRGlAQxbpd_Wc_6na_diblpMJezWOa4_cf4MkTSxK8hqZrWEDjOW6rt6dtYnlMrYk55laqtueaMnRA8JqnUHI4Z0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Airflow
- **收录日期**：2022-11-15
- **PoC 状态**：Not yet public

## 描述

Apache Airflow 是一个可编程，调度和监控的工作流平台，基于有向无环图(DAG)，Airflow 可以定义一组有依赖的任务，按照依赖依次执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/xiangpasama/p/16952833.html
- https://zhuanlan.zhihu.com/p/687753427
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Apache-Airflow-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2022-40127.md
- https://zone.ci/aliyun/ali_highrisk/11043.html
- https://zhuanlan.zhihu.com/p/584383070
- https://juejin.cn/post/7175138544012984379
- https://www.vicarius.io/vsociety/posts/rce-via-example-dag-in-apache-airflow-cve-2022-40127
- https://blog.csdn.net/sycamorelg/article/details/125601941
- https://mrxn.net/jswz/701.html
- https://github.com/Mr-xn/CVE-2022-40127
- https://hackerone.com/reports/1776476
- https://github.com/jakabakos/CVE-2022-40127-Airflow-RCE
- https://pentest-tools.com/vulnerabilities-exploits/airflow-240-remote-code-execution_3147
- https://nvd.nist.gov/vuln/detail/CVE-2022-40127
- https://lists.apache.org/thread/cf132hgm6jvzvsbpsozl3plf1r4cwysy
