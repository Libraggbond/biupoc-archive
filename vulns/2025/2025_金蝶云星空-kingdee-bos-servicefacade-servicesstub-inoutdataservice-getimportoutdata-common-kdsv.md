---
title: 金蝶云星空 /Kingdee.BOS.ServiceFacade.ServicesStub.InOutDataService.GetImportOutData.common.kdsvc 命令执行漏洞
cve: ''
severity: 严重
type: AI,HW-2025,命令执行
vendor: 金蝶
product: 金蝶云星空
published: '2025-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Hq3Khx32j0aHzfvqya1yPT9YEm9owdol0Gsw_G9RUlMChMj_Zqe6zpeNhv_zXz2R2gUXc9WQhxEpZ8dQ0FJWAN-N3ujtjjX-N1KCC-B5CucGlp_QBwYFFMpxXy4Gj2NxEYq34fuP_Moo670Rl27nEm0vGs2UkS1lheOkf8_lc_C2Tyc6
references:
- https://github.com/zan8in/pocwiki/blob/main/%E9%87%91%E8%9D%B6%E6%98%9F%E7%A9%BA%E4%BA%91K3Cloud%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.wlaqsys.com/archives/13083
- https://www.cnblogs.com/ayoung/p/18551988
- https://blog.csdn.net/yxr520yj/article/details/144836587
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6%E4%BA%91-%E6%98%9F%E7%A9%BAServiceGateway%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/jin-die-yun-xing-kong-fan-xu-lie-hua-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://www.secrss.com/articles/55737
- https://zhuanlan.zhihu.com/p/644669676
- https://www.cnblogs.com/fuchangjiang/p/17678986.html
- https://developer.aliyun.com/article/1333681
- https://stack.chaitin.com/techblog/detail/112
---

# 金蝶云星空 /Kingdee.BOS.ServiceFacade.ServicesStub.InOutDataService.GetImportOutData.common.kdsvc 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hq3Khx32j0aHzfvqya1yPT9YEm9owdol0Gsw_G9RUlMChMj_Zqe6zpeNhv_zXz2R2gUXc9WQhxEpZ8dQ0FJWAN-N3ujtjjX-N1KCC-B5CucGlp_QBwYFFMpxXy4Gj2NxEYq34fuP_Moo670Rl27nEm0vGs2UkS1lheOkf8_lc_C2Tyc6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,命令执行
- **影响产品**：金蝶云星空
- **收录日期**：2025-07-19
- **PoC 状态**：Not yet public

## 描述

金蝶云星空是一款企业管理软件，广泛应用于企业资源计划（ERP）管理。该漏洞存在于 /Kingdee.BOS.ServiceFacade.ServicesStub.InOutDataService.GetImportOutData.common.kdsvc接口中，攻击者可以通过发送特制的请求包，执行任意代码，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/%E9%87%91%E8%9D%B6%E6%98%9F%E7%A9%BA%E4%BA%91K3Cloud%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.wlaqsys.com/archives/13083
- https://www.cnblogs.com/ayoung/p/18551988
- https://blog.csdn.net/yxr520yj/article/details/144836587
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6%E4%BA%91-%E6%98%9F%E7%A9%BAServiceGateway%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/jin-die-yun-xing-kong-fan-xu-lie-hua-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://www.secrss.com/articles/55737
- https://zhuanlan.zhihu.com/p/644669676
- https://www.cnblogs.com/fuchangjiang/p/17678986.html
- https://developer.aliyun.com/article/1333681
- https://stack.chaitin.com/techblog/detail/112
