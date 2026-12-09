---
title: 百易云资产管理运营系统 imaRead.save.php SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 百易
product: 百易云资产管理运营系统
published: '2024-12-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3Q4f5vdQj39qb2YgnWw1x6_Zm03wOndZzUKioD9TJxzHhyzty2jYSPCwKnpM8Zzp1tdbCMuqL0L5ad_OWupE8pzQ5NnFLpgJv-eP9QP_mILPqWANRLNFauQYZBZq
references:
- https://ddpoc.com/DVB-2024-8537.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fufile.api.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/143035950
- https://www.cnblogs.com/LeouMaster/p/18509643
- https://cn-sec.com/archives/3193702.html
- https://mrxn.net/jswz/baiyishequ-wuser-admin-house-collect-sqli.html
- https://www.wlaqsys.com/page/3
- https://ddpoc.com/DVB-2024-8522.html
- https://cn-sec.com/archives/3271389.html
- https://cn-sec.com/archives/3229392.html
---

# 百易云资产管理运营系统 imaRead.save.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3Q4f5vdQj39qb2YgnWw1x6_Zm03wOndZzUKioD9TJxzHhyzty2jYSPCwKnpM8Zzp1tdbCMuqL0L5ad_OWupE8pzQ5NnFLpgJv-eP9QP_mILPqWANRLNFauQYZBZq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：百易云资产管理运营系统
- **收录日期**：2024-12-02
- **PoC 状态**：Not yet public

## 描述

湖南众合百易信息技术有限公司（简称：百易云）成立于2017年是一家专注于不动产领域数字化研发及服务的国家高新技术企业，公司拥有不动产领域的数字化全面解决方案、覆盖住宅、写字楼、商业中心、专业市场、产业园区、公建、后勤等多种业态、通过数字化帮助企业实现数字化转型，有效提高公司管理水平及业务办理效率、降低运营成本，公司自成立以来，已帮助众多企业实现数字化转型。百易云资产管理运营系统imaRead.save.php 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-8537.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fufile.api.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/143035950
- https://www.cnblogs.com/LeouMaster/p/18509643
- https://cn-sec.com/archives/3193702.html
- https://mrxn.net/jswz/baiyishequ-wuser-admin-house-collect-sqli.html
- https://www.wlaqsys.com/page/3
- https://ddpoc.com/DVB-2024-8522.html
- https://cn-sec.com/archives/3271389.html
- https://cn-sec.com/archives/3229392.html
