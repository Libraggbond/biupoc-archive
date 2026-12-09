---
title: LVM2 lvm2-cluster集群逻辑卷管理器守护进程拒绝服务漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: LVM2 lvm2-cluster
published: '2010-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1P4JtLzbRxSIS9d-k9X71IlAc8WPaHnKF2XBJz-XvxR_B85Fk3sxYr_NMvcTHt_kQy0EHSBQkpot4G6i4bUva1nmyhO_Dvs20EROuTSuRa-qBMF2gllGt7YcUtJ5uBEBS70
references:
- https://stack.chaitin.com/vuldb/detail/0df9c574-716f-4304-bd84-2daa76d64425
---

# LVM2 lvm2-cluster集群逻辑卷管理器守护进程拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1P4JtLzbRxSIS9d-k9X71IlAc8WPaHnKF2XBJz-XvxR_B85Fk3sxYr_NMvcTHt_kQy0EHSBQkpot4G6i4bUva1nmyhO_Dvs20EROuTSuRa-qBMF2gllGt7YcUtJ5uBEBS70) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：LVM2 lvm2-cluster
- **收录日期**：2010-08-05
- **PoC 状态**：Not yet public

## 描述

在Red Hat Global File System (GFS)以及其他产品中使用的LVM2 2.02.72之前版本中的lvm2-cluster的集群逻辑卷管理器守护进程(clvmd)没有过滤套接字连接上的客户端证书。本地用户可以借助特制的控制命令导致拒绝服务(守护进程退出或逻辑量变化)或者引起其他未明影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/0df9c574-716f-4304-bd84-2daa76d64425
