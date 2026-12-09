---
title: Sangfor EDR /tool/log/c.php文件 host 参数命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,两高一弱
vendor: 深信服
product: Sangfor EDR
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NDmwERRl9tbmtacjshEHCqU6oUL4u3CyuOfMSEaxo7_HHj1Cmg22ULRoUPqT1-Lg42X1CnB-kAGZkaVkvHt2qYzM6RmrueTZnJtyW3cHO4bW_YFQDYj3V3iQ
references:
- https://www.sqlsec.com/2020/08/edr.html
- http://www.ol4three.com/2020/09/13/WEB/Exploit/%E6%B7%B1%E4%BF%A1%E6%9C%8D/%E6%B7%B1%E4%BF%A1%E6%9C%8Dedr%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://bbs.sangfor.com.cn/forum.php?mod=viewthread&tid=119831
- https://zhuanlan.zhihu.com/p/620418212
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B7%B1%E4%BF%A1%E6%9C%8D-EDR-c.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2020-46552.md
- https://www.cnblogs.com/Yang34/p/13601652.html
- https://blog.csdn.net/qq_36197704/article/details/108141825
- https://www.sangfor.com.cn/sec_center/details/e4ffdcc25eb64371afc77222aa0ad6f7
- https://github.com/yaunsky/sangforEdr
- https://www.cnblogs.com/backlion/p/13854564.html
---

# Sangfor EDR /tool/log/c.php文件 host 参数命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NDmwERRl9tbmtacjshEHCqU6oUL4u3CyuOfMSEaxo7_HHj1Cmg22ULRoUPqT1-Lg42X1CnB-kAGZkaVkvHt2qYzM6RmrueTZnJtyW3cHO4bW_YFQDYj3V3iQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,两高一弱
- **影响产品**：Sangfor EDR
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

终端检测响应平台（EDR）是由深信服科技股份有限公司开发的终端安全解决方案。EDR管理平台支持统一化的终端资产管理、终端病毒查杀、终端合规性检查和访问控制策略管理，支持对安全事件的一键隔离处置，以及对热点事件IOC的全网威胁定位。绝大多数的 EDR 管理平台部署于内网环境中，少数系统可以通过外网地址访问。深信服终端监测响应平台（EDR）3.2.16、3.2.17、3.2.19 存在远程命令执行漏洞。攻击者可通过构造HTTP请求来利用此漏洞，成功利用此漏洞的攻击者可以在目标主机上执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sqlsec.com/2020/08/edr.html
- http://www.ol4three.com/2020/09/13/WEB/Exploit/%E6%B7%B1%E4%BF%A1%E6%9C%8D/%E6%B7%B1%E4%BF%A1%E6%9C%8Dedr%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://bbs.sangfor.com.cn/forum.php?mod=viewthread&tid=119831
- https://zhuanlan.zhihu.com/p/620418212
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B7%B1%E4%BF%A1%E6%9C%8D-EDR-c.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2020-46552.md
- https://www.cnblogs.com/Yang34/p/13601652.html
- https://blog.csdn.net/qq_36197704/article/details/108141825
- https://www.sangfor.com.cn/sec_center/details/e4ffdcc25eb64371afc77222aa0ad6f7
- https://github.com/yaunsky/sangforEdr
- https://www.cnblogs.com/backlion/p/13854564.html
