---
title: Jumpserver 3.0.0～3.10.6 后台Ansible Playbook 远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: fit2cloud
product: Jumpserver
published: '2024-03-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uO1eislkxD4-yXWcfvTPOoyAj4q0sFkTMArsq81yugJlf_5i62a4gRK3tgkEhslCp9FTgmvnyc61sJSgUyGQ33QbfTmW1ej3lMKdub36Nlz8_cWp92nhDESwE24wtZfjsBhRPg
references:
- https://avd.aliyun.com/product?prod=jumpserver
- https://stack.chaitin.com/vuldb/detail/d86761a5-e762-4ffd-853a-ed9fbd0ead7b
- https://zhi.oscs1024.com/42777.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=34772
- https://www.cdcxht.com/4/29142/1644085
- https://www.secrss.com/articles/68277
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/JumpServer-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2024-29201&CVE-2024-29202.md
- https://avd.aliyun.com/detail?id=AVD-2024-29202
- https://xxhglzx.ayit.edu.cn/info/1019/1249.htm
- https://cloud.tencent.com/developer/article/2407863
- https://www.secevery.com/toBugInfo?id=1813908553908527106
- https://blog.csdn.net/qq_43355651/article/details/137275412
- https://zhuanlan.zhihu.com/p/709777065
- https://www.leavesongs.com/PENETRATION/jumpserver-sep-2023-multiple-vulnerabilities-go-through.html
- https://github.com/jumpserver/jumpserver/security/advisories/GHSA-3wgp-q8m7-v33v
- https://github.com/jumpserver/jumpserver/security/advisories/GHSA-pjpp-cm9x-6rwj
- https://app.opencve.io/cve/?product=jumpserver&vendor=fit2cloud
- https://cloud.baidu.com/article/3299520
- https://zhuanlan.zhihu.com/p/690312025
- https://blog.nsfocus.net/jumpserver/
- https://www.sonarsource.com/blog/diving-into-jumpserver-attackers-gateway-to-internal-networks-2-2
---

# Jumpserver 3.0.0～3.10.6 后台Ansible Playbook 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uO1eislkxD4-yXWcfvTPOoyAj4q0sFkTMArsq81yugJlf_5i62a4gRK3tgkEhslCp9FTgmvnyc61sJSgUyGQ33QbfTmW1ej3lMKdub36Nlz8_cWp92nhDESwE24wtZfjsBhRPg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Jumpserver
- **收录日期**：2024-03-30
- **PoC 状态**：Not yet public

## 描述

JumpServer 是开源的堡垒机和运维安全审计系统。JumpServer 3.0版本开始引入批量下发作业功能，在其3.10.7之前版本中，攻击者可以通过构建恶意 playbook 模板绕过Ansible中的输入验证机制从而在 Celery 容器中以root权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/product?prod=jumpserver
- https://stack.chaitin.com/vuldb/detail/d86761a5-e762-4ffd-853a-ed9fbd0ead7b
- https://zhi.oscs1024.com/42777.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=34772
- https://www.cdcxht.com/4/29142/1644085
- https://www.secrss.com/articles/68277
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/JumpServer-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2024-29201&CVE-2024-29202.md
- https://avd.aliyun.com/detail?id=AVD-2024-29202
- https://xxhglzx.ayit.edu.cn/info/1019/1249.htm
- https://cloud.tencent.com/developer/article/2407863
- https://www.secevery.com/toBugInfo?id=1813908553908527106
- https://blog.csdn.net/qq_43355651/article/details/137275412
- https://zhuanlan.zhihu.com/p/709777065
- https://www.leavesongs.com/PENETRATION/jumpserver-sep-2023-multiple-vulnerabilities-go-through.html
- https://github.com/jumpserver/jumpserver/security/advisories/GHSA-3wgp-q8m7-v33v
- https://github.com/jumpserver/jumpserver/security/advisories/GHSA-pjpp-cm9x-6rwj
- https://app.opencve.io/cve/?product=jumpserver&vendor=fit2cloud
- https://cloud.baidu.com/article/3299520
- https://zhuanlan.zhihu.com/p/690312025
- https://blog.nsfocus.net/jumpserver/
- https://www.sonarsource.com/blog/diving-into-jumpserver-attackers-gateway-to-internal-networks-2-2
