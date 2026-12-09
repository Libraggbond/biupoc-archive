---
title: Gitlab Project import 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: gitlab
product: GitLab
published: '2022-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gXyJFGJwMEU_mqkXQKMsMqilc1Drz6zozKmpC1oHNO2YF95DDLTYkif7R8ZUUrXTEXeGY_oM1Rb-H7j1fEROQ756Ae5rhcD-qg
references:
- https://avd.aliyun.com/detail?id=AVD-2022-2185
- https://starlabs.sg/blog/2022/07-gitlab-project-import-rce-analysis-cve-2022-2185/
- https://cloud.tencent.com/developer/article/2551220
- https://gitlab.com/gitlab-org/gitlab/-/issues/366088
- https://nvd.nist.gov/vuln/detail/CVE-2022-2185
- https://blog.csdn.net/cups107/article/details/126501687
- https://github.com/Cryin/Paper/blob/master/Gitlab%20Projects%20Import%20RCE%20Analysis.md
- https://nosec.org/m/share/5023.html
---

# Gitlab Project import 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gXyJFGJwMEU_mqkXQKMsMqilc1Drz6zozKmpC1oHNO2YF95DDLTYkif7R8ZUUrXTEXeGY_oM1Rb-H7j1fEROQ756Ae5rhcD-qg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：GitLab
- **收录日期**：2022-07-06
- **PoC 状态**：Not yet public

## 描述

GitLab是一个用于仓库管理系统的开源项目。漏洞利用需要经过登录认证，经过认证的攻击者可以利用project导入功能执行任意代码，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-2185
- https://starlabs.sg/blog/2022/07-gitlab-project-import-rce-analysis-cve-2022-2185/
- https://cloud.tencent.com/developer/article/2551220
- https://gitlab.com/gitlab-org/gitlab/-/issues/366088
- https://nvd.nist.gov/vuln/detail/CVE-2022-2185
- https://blog.csdn.net/cups107/article/details/126501687
- https://github.com/Cryin/Paper/blob/master/Gitlab%20Projects%20Import%20RCE%20Analysis.md
- https://nosec.org/m/share/5023.html
