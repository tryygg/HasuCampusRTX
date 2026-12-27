#pragma once
// C++ texture stream interfaces from Microsoft.Web.WebView2 1.0.4392-prerelease,
// WebView2Experimental.h. Kept separate from the stable loader used by this app.
/*
Copyright (C) Microsoft Corporation. All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

   * Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
   * Redistributions in binary form must reproduce the above
copyright notice, this list of conditions and the following disclaimer
in the documentation and/or other materials provided with the
distribution.
   * The name of Microsoft Corporation, or the names of its contributors
may not be used to endorse or promote products derived from this
software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
*/
#include "WebView2.h"
struct ICoreWebView2ExperimentalEnvironment12;
struct ICoreWebView2ExperimentalTextureStream;
struct ICoreWebView2ExperimentalRenderAdapterLUIDChangedEventHandler;
struct ICoreWebView2ExperimentalTextureStreamStartRequestedEventHandler;
struct ICoreWebView2ExperimentalTextureStreamStoppedEventHandler;
struct ICoreWebView2ExperimentalTexture;
struct ICoreWebView2ExperimentalTextureStreamErrorReceivedEventHandler;
struct ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventHandler;
struct ICoreWebView2ExperimentalTextureStreamWebTextureStreamStoppedEventHandler;
struct ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventArgs;
struct ICoreWebView2ExperimentalWebTexture;

MIDL_INTERFACE("96c27a45-f142-4873-80ad-9d0cd899b2b9")
    ICoreWebView2ExperimentalEnvironment12 : public IUnknown
    {
    public:
        virtual HRESULT STDMETHODCALLTYPE CreateTextureStream(
            /* [in] */ LPCWSTR streamId,
            /* [in] */ IUnknown *d3dDevice,
            /* [retval][out] */ ICoreWebView2ExperimentalTextureStream **value) = 0;

        virtual /* [propget] */ HRESULT STDMETHODCALLTYPE get_RenderAdapterLUID(
            /* [retval][out] */ UINT64 *value) = 0;

        virtual HRESULT STDMETHODCALLTYPE add_RenderAdapterLUIDChanged(
            /* [in] */ ICoreWebView2ExperimentalRenderAdapterLUIDChangedEventHandler *eventHandler,
            /* [out] */ EventRegistrationToken *token) = 0;

        virtual HRESULT STDMETHODCALLTYPE remove_RenderAdapterLUIDChanged(
            /* [in] */ EventRegistrationToken token) = 0;

    };
MIDL_INTERFACE("afca8431-633f-4528-abfe-7fc3bedd8962")
    ICoreWebView2ExperimentalTextureStream : public IUnknown
    {
    public:
        virtual /* [propget] */ HRESULT STDMETHODCALLTYPE get_Id(
            /* [retval][out] */ LPWSTR *value) = 0;

        virtual HRESULT STDMETHODCALLTYPE AddAllowedOrigin(
            /* [in] */ LPCWSTR origin,
            /* [in] */ BOOL value) = 0;

        virtual HRESULT STDMETHODCALLTYPE RemoveAllowedOrigin(
            /* [in] */ LPCWSTR origin) = 0;

        virtual HRESULT STDMETHODCALLTYPE add_StartRequested(
            /* [in] */ ICoreWebView2ExperimentalTextureStreamStartRequestedEventHandler *eventHandler,
            /* [out] */ EventRegistrationToken *token) = 0;

        virtual HRESULT STDMETHODCALLTYPE remove_StartRequested(
            /* [in] */ EventRegistrationToken token) = 0;

        virtual HRESULT STDMETHODCALLTYPE add_Stopped(
            /* [in] */ ICoreWebView2ExperimentalTextureStreamStoppedEventHandler *eventHandler,
            /* [out] */ EventRegistrationToken *token) = 0;

        virtual HRESULT STDMETHODCALLTYPE remove_Stopped(
            /* [in] */ EventRegistrationToken token) = 0;

        virtual HRESULT STDMETHODCALLTYPE CreateTexture(
            /* [in] */ UINT32 widthInTexels,
            /* [in] */ UINT32 heightInTexels,
            /* [retval][out] */ ICoreWebView2ExperimentalTexture **texture) = 0;

        virtual HRESULT STDMETHODCALLTYPE GetAvailableTexture(
            /* [retval][out] */ ICoreWebView2ExperimentalTexture **texture) = 0;

        virtual HRESULT STDMETHODCALLTYPE CloseTexture(
            /* [in] */ ICoreWebView2ExperimentalTexture *texture) = 0;

        virtual HRESULT STDMETHODCALLTYPE PresentTexture(
            /* [in] */ ICoreWebView2ExperimentalTexture *texture) = 0;

        virtual HRESULT STDMETHODCALLTYPE Stop( void) = 0;

        virtual HRESULT STDMETHODCALLTYPE add_ErrorReceived(
            /* [in] */ ICoreWebView2ExperimentalTextureStreamErrorReceivedEventHandler *eventHandler,
            /* [out] */ EventRegistrationToken *token) = 0;

        virtual HRESULT STDMETHODCALLTYPE remove_ErrorReceived(
            /* [in] */ EventRegistrationToken token) = 0;

        virtual HRESULT STDMETHODCALLTYPE SetD3DDevice(
            /* [in] */ IUnknown *d3dDevice) = 0;

        virtual HRESULT STDMETHODCALLTYPE add_WebTextureReceived(
            /* [in] */ ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventHandler *eventHandler,
            /* [out] */ EventRegistrationToken *token) = 0;

        virtual HRESULT STDMETHODCALLTYPE remove_WebTextureReceived(
            /* [in] */ EventRegistrationToken token) = 0;

        virtual HRESULT STDMETHODCALLTYPE add_WebTextureStreamStopped(
            /* [in] */ ICoreWebView2ExperimentalTextureStreamWebTextureStreamStoppedEventHandler *eventHandler,
            /* [out] */ EventRegistrationToken *token) = 0;

        virtual HRESULT STDMETHODCALLTYPE remove_WebTextureStreamStopped(
            /* [in] */ EventRegistrationToken token) = 0;

    };
MIDL_INTERFACE("9ea4228c-295a-11ed-a261-0242ac120002")
    ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventHandler : public IUnknown
    {
    public:
        virtual HRESULT STDMETHODCALLTYPE Invoke(
            /* [in] */ ICoreWebView2ExperimentalTextureStream *sender,
            /* [in] */ ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventArgs *args) = 0;

    };
MIDL_INTERFACE("a4c2fa3a-295a-11ed-a261-0242ac120002")
    ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventArgs : public IUnknown
    {
    public:
        virtual /* [propget] */ HRESULT STDMETHODCALLTYPE get_WebTexture(
            /* [retval][out] */ ICoreWebView2ExperimentalWebTexture **value) = 0;

    };
MIDL_INTERFACE("b94265ae-4c1e-11ed-bdc3-0242ac120002")
    ICoreWebView2ExperimentalWebTexture : public IUnknown
    {
    public:
        virtual /* [propget] */ HRESULT STDMETHODCALLTYPE get_Handle(
            /* [retval][out] */ HANDLE *value) = 0;

        virtual /* [propget] */ HRESULT STDMETHODCALLTYPE get_Resource(
            /* [retval][out] */ IUnknown **value) = 0;

        virtual /* [propget] */ HRESULT STDMETHODCALLTYPE get_Timestamp(
            /* [retval][out] */ UINT64 *value) = 0;

    };
