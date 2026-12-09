---
title: 用友NC XbrlPersistenceServlet 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iV9hblSxfQBvaDC4F6B78MZkNB-Bh-OUHOEGgkUcY7pEwI7o9Stdk8L51Nu_ZOkzjFguDOdqr1L3LTTZtx6DQGvvtypHDQuyr4ngMZt3CFWd7I3rDC_Ng3M
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-XbrlPersistenceServlet%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96.md
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://github.com/j2ekim/YonyouNC_Tip
- https://cn-sec.com/archives/1852288.html
- https://zone.huoxian.cn/d/194-nc
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://cn-sec.com/archives/2229300.html
- https://disk.scan.cm/zlsec/zlsec_info/document/wiki/_book/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20XbrlPersistenceServlet%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96.html?hash=6b2qz0V8
---

# 用友NC XbrlPersistenceServlet 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iV9hblSxfQBvaDC4F6B78MZkNB-Bh-OUHOEGgkUcY7pEwI7o9Stdk8L51Nu_ZOkzjFguDOdqr1L3LTTZtx6DQGvvtypHDQuyr4ngMZt3CFWd7I3rDC_Ng3M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-01-06
- **PoC 状态**：Not yet public

## 描述

用友 NC uap.xbrl.persistenceImpl.XbrlPersistenceServlet反序列化

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-XbrlPersistenceServlet%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96.md
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://github.com/j2ekim/YonyouNC_Tip
- https://cn-sec.com/archives/1852288.html
- https://zone.huoxian.cn/d/194-nc
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://cn-sec.com/archives/2229300.html
- https://disk.scan.cm/zlsec/zlsec_info/document/wiki/_book/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20XbrlPersistenceServlet%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96.html?hash=6b2qz0V8
