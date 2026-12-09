---
title: 亿赛通电子文档安全系统 /CDGServer3/sync/user 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,两高一弱
vendor: ''
product: 亿赛通电子文档安全系统
published: '2025-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xSOHnVx91l22ARf64L7aGNrhDYwVm7DzXmN_563XriPPjVeZbx33Ybi37Yxsc_wEKo8MsEXueXESt7NXeL5baJiUtnk3jCUll6sdMGKdygmUA1A9Wo8FdIAAWUH84zCImnHRN00
references:
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/CDGServer3_old.md
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://zhousa.com/archives/33962.html
- https://github.com/eeeeeeeeee-code/POC
- https://cn-sec.com/archives/2504724.html
- https://www.secevery.com/toBugInfo?id=1759781539190845441
---

# 亿赛通电子文档安全系统 /CDGServer3/sync/user 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xSOHnVx91l22ARf64L7aGNrhDYwVm7DzXmN_563XriPPjVeZbx33Ybi37Yxsc_wEKo8MsEXueXESt7NXeL5baJiUtnk3jCUll6sdMGKdygmUA1A9Wo8FdIAAWUH84zCImnHRN00) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,两高一弱
- **影响产品**：亿赛通电子文档安全系统
- **收录日期**：2025-01-10
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统（简称：CDG）是一款电子文档安全加密软件，该系统利用驱动层透明加密技术，通过对电子文档的加密保护，防止内部员工泄密和外部人员非法窃取企业核心重要数据资产，对电子文档进行全生命周期防护，系统具有透明加密、主动加密、智能加密等多种加密方式，用户可根据部门涉密程度的不同（如核心部门和普通部门），部署力度轻重不一的梯度式文档加密防护，实现技术、管理、审计进行有机的结合，在内部构建起立体化的整体信息防泄露体系，使得成本、效率和安全三者达到平衡，实现电子文档的数据安全。系统的 /CDGServer3/sync/user 接口存在反序列化漏洞，导致攻击者可以向接口执行JNDI注入，造成远程命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/CDGServer3_old.md
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://zhousa.com/archives/33962.html
- https://github.com/eeeeeeeeee-code/POC
- https://cn-sec.com/archives/2504724.html
- https://www.secevery.com/toBugInfo?id=1759781539190845441
