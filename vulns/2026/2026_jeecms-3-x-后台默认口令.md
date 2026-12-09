---
title: jeeCMS 3.X 后台默认口令
cve: ''
severity: 严重
type: 默认口令,两高一弱2025,两高一弱
vendor: ''
product: jeeCMS
published: '2026-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C0dPEkvW3z_LOYx2MQpemlPmhQHkxIvUtYsuHV_IqPzzVY0ycjpkQ-I9cMiV_AtmgX5cXzkoiU8
references:
- https://qkl.seebug.org/vuldb/ssvid-94832
- https://blog.csdn.net/kelenwait/article/details/118437326
- https://cloud.tencent.com/developer/article/2128564
- https://www.zixuephp.com/wzht/webanquan/20150417_33724.html
- https://comate.baidu.com/zh/page/670eerbq5tm
- https://blog.csdn.net/NilLazy/article/details/53358998
- https://blog.csdn.net/weixin_29327977/article/details/158163694
- https://blog.csdn.net/kiwi8/article/details/155249745
- https://blog.csdn.net/weixin_28607671/article/details/158197237
---

# jeeCMS 3.X 后台默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C0dPEkvW3z_LOYx2MQpemlPmhQHkxIvUtYsuHV_IqPzzVY0ycjpkQ-I9cMiV_AtmgX5cXzkoiU8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令,两高一弱2025,两高一弱
- **影响产品**：jeeCMS
- **收录日期**：2026-02-25
- **PoC 状态**：Not yet public

## 描述

JeeCMS 3.X 版本后台系统存在默认口令风险。若系统在部署后未及时修改默认管理员账号密码，攻击者可通过公开的默认凭据直接登录后台管理系统，从而获得系统管理权限。该问题属于弱口令/默认口令安全隐患，常见于未进行安全加固的初始部署环境。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-94832
- https://blog.csdn.net/kelenwait/article/details/118437326
- https://cloud.tencent.com/developer/article/2128564
- https://www.zixuephp.com/wzht/webanquan/20150417_33724.html
- https://comate.baidu.com/zh/page/670eerbq5tm
- https://blog.csdn.net/NilLazy/article/details/53358998
- https://blog.csdn.net/weixin_29327977/article/details/158163694
- https://blog.csdn.net/kiwi8/article/details/155249745
- https://blog.csdn.net/weixin_28607671/article/details/158197237
