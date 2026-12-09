---
title: 明源云ERP接口管家 /myunke/ApiUpdateTool/ApiUpdate.ashx 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 明源云
product: 明源云ERP
published: '2023-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LFvXZtG3GDl5TgZmyzqVfTCzCvPdbbL8iAOVxFEzjgTMjpKraHp07Ps-c1sAEz_v8WnoahfeYBj0mcU30DroEjcAo5CpVCWF6FltXul71ouqugyj0HNidwVVH8qfQX9IO3E-x_WKtiEYDQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%98%8E%E6%BA%90%E4%BA%91-ERP%E7%B3%BB%E7%BB%9F-%E6%8E%A5%E5%8F%A3%E7%AE%A1%E5%AE%B6-ApiUpdate.ashx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/87c098d3-0e87-4e9f-b646-59958f0aa025
- https://github.com/emadshanab/goby-POC3/blob/master/2023HW/2023.8.15/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3%E7%AE%A1%E5%AE%B6ApiUpdate.ashx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.py
- https://www.lsgx.com.cn/info/tzgg_info/8893.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91%20ERP%20ApiUpdate.ashx%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1960112.html
- https://www.ddpoc.com/DVB-2023-4981.html
- https://wxb.fzu.edu.cn/info/1015/1775.htm
- https://cn-sec.com/archives/2327330.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
---

# 明源云ERP接口管家 /myunke/ApiUpdateTool/ApiUpdate.ashx 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LFvXZtG3GDl5TgZmyzqVfTCzCvPdbbL8iAOVxFEzjgTMjpKraHp07Ps-c1sAEz_v8WnoahfeYBj0mcU30DroEjcAo5CpVCWF6FltXul71ouqugyj0HNidwVVH8qfQX9IO3E-x_WKtiEYDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：明源云ERP
- **收录日期**：2023-05-22
- **PoC 状态**：Not yet public

## 描述

明源云ERP是一款由明源云科技有限公司开发的企业管理软件。明源云ERP产品旨在帮助企业实现数字化、智能化的管理，提高企业运营效率和核心竞争力。其中 ApiUpdate.ashx 文件存在任意文件上传漏洞，攻击者通过构造特殊的ZIP压缩包可以上传任意文件，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%98%8E%E6%BA%90%E4%BA%91-ERP%E7%B3%BB%E7%BB%9F-%E6%8E%A5%E5%8F%A3%E7%AE%A1%E5%AE%B6-ApiUpdate.ashx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/87c098d3-0e87-4e9f-b646-59958f0aa025
- https://github.com/emadshanab/goby-POC3/blob/master/2023HW/2023.8.15/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3%E7%AE%A1%E5%AE%B6ApiUpdate.ashx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.py
- https://www.lsgx.com.cn/info/tzgg_info/8893.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91%20ERP%20ApiUpdate.ashx%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1960112.html
- https://www.ddpoc.com/DVB-2023-4981.html
- https://wxb.fzu.edu.cn/info/1015/1775.htm
- https://cn-sec.com/archives/2327330.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
