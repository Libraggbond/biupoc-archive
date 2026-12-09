---
title: 企望制造ERP系统 comboxstore 远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: 企望制造ERP系统
published: '2024-06-21 17:37:44'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q5ZZX2TbKQX_j0rfzUxbu-YgbXzsuIs3PEuQ7fgJ7l2MmZByZ7KYkucqayjqACk3Mhv9A2PKD11wVPeKWZJxYkgRnqBWgojbCi2pSjB4aJTT8dU69Q
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0-ERP-comboxstore.action-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/657269281
- https://developer.aliyun.com/article/1332123
- https://github.com/luck-ying/Library-POC/blob/master/2023HW/2023.8.13/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP_comboxstore.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://cn-sec.com/archives/2051455.html
- https://github.com/gallopsec/Hope_Erp
- https://cn-sec.com/archives/2038791.html
- https://www.ddpoc.com/DVB-2022-3674.html
- https://github.com/zjr-g/wy876_POC/blob/main/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0%20ERP%20comboxstore.action%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2150767.html
- https://cn-sec.com/archives/2184033.html
---

# 企望制造ERP系统 comboxstore 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q5ZZX2TbKQX_j0rfzUxbu-YgbXzsuIs3PEuQ7fgJ7l2MmZByZ7KYkucqayjqACk3Mhv9A2PKD11wVPeKWZJxYkgRnqBWgojbCi2pSjB4aJTT8dU69Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：企望制造ERP系统
- **收录日期**：2024-06-21 17:37:44
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0-ERP-comboxstore.action-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/657269281
- https://developer.aliyun.com/article/1332123
- https://github.com/luck-ying/Library-POC/blob/master/2023HW/2023.8.13/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP_comboxstore.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://cn-sec.com/archives/2051455.html
- https://github.com/gallopsec/Hope_Erp
- https://cn-sec.com/archives/2038791.html
- https://www.ddpoc.com/DVB-2022-3674.html
- https://github.com/zjr-g/wy876_POC/blob/main/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0%20ERP%20comboxstore.action%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2150767.html
- https://cn-sec.com/archives/2184033.html
