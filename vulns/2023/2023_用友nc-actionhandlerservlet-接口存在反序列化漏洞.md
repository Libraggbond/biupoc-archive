---
title: 用友NC ActionHandlerServlet 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sZ2SsnTU_X7z52ISgWBmpDIlIuprZ9BWe8jdhjDldzVzEMw_j_IUtMZGo5QOam1urQZ8fUNLaJ-DoU1OEJdQN3LoUGCx_c2VeAq1PmXoOzBKLLI_bK0u
references:
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://bbs.kanxue.com/thread-278455.htm
- http://buaq.net/go-174749.html
- https://www.ddpoc.com/DVB-2024-6906.html
- https://developer.baidu.com/article/details/2773407
- https://zone.ci/aliyun/ali_highrisk/11530.html
- https://avd.aliyun.com/detail?id=AVD-2022-1399795
- https://cn-sec.com/archives/1933512.html
- https://www.secrss.com/articles/54803
- https://blog.nsfocus.net/nc/
- https://hackeyes.github.io/2021/04/16/%E7%94%A8%E5%8F%8BNC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://github.com/wafinfo/NCTOOls
- https://avd.aliyun.com/high-risk/list?page=28
---

# 用友NC ActionHandlerServlet 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sZ2SsnTU_X7z52ISgWBmpDIlIuprZ9BWe8jdhjDldzVzEMw_j_IUtMZGo5QOam1urQZ8fUNLaJ-DoU1OEJdQN3LoUGCx_c2VeAq1PmXoOzBKLLI_bK0u) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-01-06
- **PoC 状态**：Not yet public

## 描述

用友 NC com.ufida.zior.console.ActionHandlerServlet反序列化

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://bbs.kanxue.com/thread-278455.htm
- http://buaq.net/go-174749.html
- https://www.ddpoc.com/DVB-2024-6906.html
- https://developer.baidu.com/article/details/2773407
- https://zone.ci/aliyun/ali_highrisk/11530.html
- https://avd.aliyun.com/detail?id=AVD-2022-1399795
- https://cn-sec.com/archives/1933512.html
- https://www.secrss.com/articles/54803
- https://blog.nsfocus.net/nc/
- https://hackeyes.github.io/2021/04/16/%E7%94%A8%E5%8F%8BNC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://github.com/wafinfo/NCTOOls
- https://avd.aliyun.com/high-risk/list?page=28
