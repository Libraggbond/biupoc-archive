---
title: Apache Airflow Docker Provider <3.0 example dag 远程代码执行漏洞
cve: ''
severity: 高危
type: 其他
vendor: apache
product: Apache Airflow
published: '2022-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jzjzsbNymCWe_5a0CZ_CrfwA_W0M_vDj3DyfKty_LprhSCHHNaf0yvHRKCA3aLcnv45BNrm9z6cZSGH9ECrw0O8k8y-wSptXussBsFFe6yG2oKV8z0qpEGk5cvOU9Hzd-g
references:
- https://hackerone.com/reports/1671140
- https://lists.apache.org/thread/614p38nf4gbk8xhvnskj9b1sqo2dknkb
- https://security.zone.ci/aliyun/ali_highrisk/303783.html
- https://blog.csdn.net/bocco/article/details/126390657
- https://avd.aliyun.com/detail?id=AVD-2022-1427629
- https://www.cve.org/CVERecord?id=CVE-2022-38362
- https://nic.zjtu.edu.cn/content/aqjs/202208/1870.html
- https://github.com/advisories/GHSA-746v-hfh2-xphm
- https://www.venustech.com.cn/new_type/aqtg/20220817/24332.html
- https://advisories.gitlab.com/pypi/apache-airflow-providers-docker/CVE-2022-38362/
---

# Apache Airflow Docker Provider <3.0 example dag 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jzjzsbNymCWe_5a0CZ_CrfwA_W0M_vDj3DyfKty_LprhSCHHNaf0yvHRKCA3aLcnv45BNrm9z6cZSGH9ECrw0O8k8y-wSptXussBsFFe6yG2oKV8z0qpEGk5cvOU9Hzd-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Apache Airflow
- **收录日期**：2022-08-19
- **PoC 状态**：Not yet public

## 描述

Apache Airflow Docker Provider 在 3.0 以下版本提供给的dag示例中存在远程代码执行漏洞，攻击者可利用其在Airflow worker上执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://hackerone.com/reports/1671140
- https://lists.apache.org/thread/614p38nf4gbk8xhvnskj9b1sqo2dknkb
- https://security.zone.ci/aliyun/ali_highrisk/303783.html
- https://blog.csdn.net/bocco/article/details/126390657
- https://avd.aliyun.com/detail?id=AVD-2022-1427629
- https://www.cve.org/CVERecord?id=CVE-2022-38362
- https://nic.zjtu.edu.cn/content/aqjs/202208/1870.html
- https://github.com/advisories/GHSA-746v-hfh2-xphm
- https://www.venustech.com.cn/new_type/aqtg/20220817/24332.html
- https://advisories.gitlab.com/pypi/apache-airflow-providers-docker/CVE-2022-38362/
