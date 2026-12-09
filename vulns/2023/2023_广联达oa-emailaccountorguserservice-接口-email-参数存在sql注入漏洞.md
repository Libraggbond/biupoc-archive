---
title: 广联达OA EmailAccountOrgUserService 接口 email 参数存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 广联达
product: 广联达OA
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EgnmgmlRxgFsZwZWym1G4QCp2BzaIbO0HmSkqO8lb4vImvv7FS55MTQu8cycPYhnkLRcMWzfR6FEah4ujfR_hzLuO8_JHBXm7_qwveZL1eJOM1wyO0mZWPlBU6uRblhg5y3KhjEcn8nt4w
references:
- https://blog.csdn.net/qq_36618918/article/details/135915705
- https://github.com/OracleNep/GlodonScan
- https://cn-sec.com/archives/3451974.html
- https://stack.chaitin.com/techblog/detail/180
- https://github.com/OracleNep/GlodonScan/blob/main/EXP.md
- https://developer.aliyun.com/article/1333017
---

# 广联达OA EmailAccountOrgUserService 接口 email 参数存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EgnmgmlRxgFsZwZWym1G4QCp2BzaIbO0HmSkqO8lb4vImvv7FS55MTQu8cycPYhnkLRcMWzfR6FEah4ujfR_hzLuO8_JHBXm7_qwveZL1eJOM1wyO0mZWPlBU6uRblhg5y3KhjEcn8nt4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：广联达OA
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

广联达科技股份有限公司作为数字建筑平台服务商,围绕工程项目的全生命周期,为客户提供数字化软硬件产品、解决方案及相关服务。广讯通(linkworks) EmailAccountOrgUserService email参数存在sql注入，可对系统执行sql操作，获取数据库等信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_36618918/article/details/135915705
- https://github.com/OracleNep/GlodonScan
- https://cn-sec.com/archives/3451974.html
- https://stack.chaitin.com/techblog/detail/180
- https://github.com/OracleNep/GlodonScan/blob/main/EXP.md
- https://developer.aliyun.com/article/1333017
