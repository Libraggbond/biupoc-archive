---
title: 满客宝智慧食堂预定系统 /yuding/selectUserByOrgId.action 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问,HW-2024
vendor: ''
product: 满客宝智慧食堂预定系统
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zdQzo58DM3negXyj5vCyE9pYcxCOvE9Vvs4QnFuwWI7TkfoKpkuU-zPgemO_QspB5D7_42ODCfL2gYOkH_-OQdN554KFjk82QRIlTJeFf2wfUuK8zA5UXRKw9QDwR0mMl1cjZMXGENcqaR4yU-HcmrKx3A
references:
- https://github.com/hackoadmin/POC2/blob/main/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9F/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9FselectUserByOrgId%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/140850725
- https://rivers.chaitin.cn/blog/cqouqth0lnec5jjugac0
- https://cn-sec.com/archives/3038872.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://www.wwlib.cn/index.php/artread/artid/14739.html
- https://www.ddpoc.com/DVB-2023-5463.html
- https://github.com/Popo-data/-selectUserByOrgId-
- https://cn-sec.com/archives/3023334.html
---

# 满客宝智慧食堂预定系统 /yuding/selectUserByOrgId.action 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zdQzo58DM3negXyj5vCyE9pYcxCOvE9Vvs4QnFuwWI7TkfoKpkuU-zPgemO_QspB5D7_42ODCfL2gYOkH_-OQdN554KFjk82QRIlTJeFf2wfUuK8zA5UXRKw9QDwR0mMl1cjZMXGENcqaR4yU-HcmrKx3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问,HW-2024
- **影响产品**：满客宝智慧食堂预定系统
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

满客宝智慧食堂系统由正奇晟业(北京)科技有限公司开发，旨在通过科技手段提升食学的服务水平和就餐体验。该系统支持多种食堂就餐形式，如自选餐、自助餐、档口就餐、预订取餐等，满足不同场景下的餐饮需求，系统是一款专为学校、企业等团餐场景设计的智慧化解决方案，该系统通过集成人脸识别日技术、信息化管理系统以及多种智能硬件设备，实现了食堂运营的高效化、智能化和便捷化。由于满客宝智慧食堂系统 selectUserByOrgld 接口处未进行权限控制，导致未经身份验证的远程攻击者可以未授权访问，泄需系统用户账号密码等信息，进一步破解即可登录系统后台，使系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9F/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9FselectUserByOrgId%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/140850725
- https://rivers.chaitin.cn/blog/cqouqth0lnec5jjugac0
- https://cn-sec.com/archives/3038872.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://www.wwlib.cn/index.php/artread/artid/14739.html
- https://www.ddpoc.com/DVB-2023-5463.html
- https://github.com/Popo-data/-selectUserByOrgId-
- https://cn-sec.com/archives/3023334.html
